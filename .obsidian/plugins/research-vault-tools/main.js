/* Research Vault Tools - plain JavaScript, no build step needed. */
const { Plugin, Notice, PluginSettingTab, Setting, TFile } = require("obsidian");
const { execFile } = require("child_process");
const path = require("path");
const fs = require("fs");
const os = require("os");

const DEFAULTS = {
  importCommand: "obsidian-zotero-desktop-connector:zdc-exp-Paper note",
  display: "link",
  pythonPath: "",
  zoteroDir: "",
};

module.exports = class ResearchVaultTools extends Plugin {
  async onload() {
    this.settings = Object.assign({}, DEFAULTS, await this.loadData());

    this.addCommand({
      id: "paper-note-with-full-text",
      name: "Paper note with full text",
      callback: () => this.importWithFullText(),
    });
    this.addCommand({
      id: "add-full-text-current",
      name: "Add full text to current paper note",
      checkCallback: (checking) => {
        const file = this.app.workspace.getActiveFile();
        if (!this.isPaper(file)) return false;
        if (!checking) this.extract(file.basename);
        return true;
      },
    });
    this.addCommand({
      id: "open-full-text-beside",
      name: "Open full text of current paper beside it",
      checkCallback: (checking) => {
        const file = this.app.workspace.getActiveFile();
        if (!this.isPaper(file)) return false;
        const ft = this.app.vault.getAbstractFileByPath(`Papers/fulltext/${file.basename}_fulltext.md`);
        if (!(ft instanceof TFile)) return false;
        if (!checking) this.app.workspace.getLeaf("split").openFile(ft);
        return true;
      },
    });
    this.addCommand({
      id: "add-full-text-all",
      name: "Add full text to all papers",
      callback: () => this.extract(null),
    });
    this.addRibbonIcon("file-text", "Paper note with full text", () => this.importWithFullText());
    this.addSettingTab(new ResearchVaultSettings(this.app, this));
  }

  isPaper(file) {
    return file instanceof TFile && file.extension === "md" && file.path.startsWith("Papers/")
      && !file.path.startsWith("Papers/fulltext/") && !file.basename.startsWith("_");
  }

  importWithFullText() {
    const commands = this.app.commands;
    if (!commands.findCommand(this.settings.importCommand)) {
      new Notice("Zotero Integration import command not found. Check that Zotero Integration is enabled and has an import format called \"Paper note\" (or change the command in Research Vault Tools settings).", 12000);
      return;
    }
    const started = Date.now();
    let finished = false;
    const onChange = (file) => {
      if (finished || !this.isPaper(file)) return;
      if (file.stat && file.stat.mtime < started - 2000) return;
      finished = true;
      stop();
      // Wait until Zotero Integration has finished writing the note (it contains the Zotero link
      // and its size stops changing), then extract. Gives up waiting after 60 seconds.
      let lastSize = -1;
      let tries = 0;
      const poll = async () => {
        tries += 1;
        const text = await this.app.vault.read(file);
        const ready = text.includes("zotero://") && text.length === lastSize;
        lastSize = text.length;
        if (ready || tries >= 60) this.extract(file.basename);
        else window.setTimeout(poll, 1000);
      };
      window.setTimeout(poll, 1000);
    };
    const refCreate = this.app.vault.on("create", onChange);
    const refModify = this.app.vault.on("modify", onChange);
    const timer = window.setTimeout(() => stop(), 10 * 60 * 1000);
    const stop = () => {
      this.app.vault.offref(refCreate);
      this.app.vault.offref(refModify);
      window.clearTimeout(timer);
    };
    commands.executeCommandById(this.settings.importCommand);
  }

  findPython() {
    if (this.settings.pythonPath) return this.settings.pythonPath;
    if (process.platform === "win32") return "python";
    const home = os.homedir();
    const candidates = [
      "/opt/homebrew/bin/python3", "/usr/local/bin/python3",
      `${home}/anaconda3/bin/python3`, `${home}/opt/anaconda3/bin/python3`,
      `${home}/miniconda3/bin/python3`, `${home}/miniforge3/bin/python3`,
      "/usr/bin/python3",
    ];
    return candidates.find((p) => fs.existsSync(p)) || "python3";
  }

  extract(citekey) {
    const base = this.app.vault.adapter.basePath;
    const script = path.join(base, "scripts", "extract_fulltext.py");
    if (!fs.existsSync(script)) {
      new Notice("scripts/extract_fulltext.py not found in this vault.", 8000);
      return;
    }
    const args = [script, ...(citekey ? ["--citekey", citekey] : ["--all"]), "--display", this.settings.display];
    if (this.settings.zoteroDir) args.push("--zotero-dir", this.settings.zoteroDir);
    const sep = process.platform === "win32" ? ";" : ":";
    const env = Object.assign({}, process.env, {
      PATH: ["/opt/homebrew/bin", "/usr/local/bin", process.env.PATH || ""].join(sep),
    });
    const working = new Notice(`Extracting full text${citekey ? ` of ${citekey}` : " of all papers"}...`, 0);
    execFile(this.findPython(), args, { cwd: base, env, timeout: 10 * 60 * 1000, maxBuffer: 20 * 1024 * 1024 },
      (error, stdout, stderr) => {
        working.hide();
        if (error) {
          console.error("Research Vault Tools:", error, stderr);
          new Notice(`Full text failed: ${(stderr || error.message).trim().slice(0, 400)}`, 15000);
          return;
        }
        const lines = stdout.trim().split("\n").filter(Boolean);
        new Notice(lines.slice(0, 8).join("\n") || "Full text: nothing to do.", 10000);
      });
  }

  async saveSettings() {
    await this.saveData(this.settings);
  }
};

class ResearchVaultSettings extends PluginSettingTab {
  constructor(app, plugin) {
    super(app, plugin);
    this.plugin = plugin;
  }

  display() {
    const { containerEl } = this;
    containerEl.empty();
    const s = this.plugin.settings;
    new Setting(containerEl)
      .setName("Full text in the paper note")
      .setDesc("Link: fast, opens the text with one click. Embed: the whole text inside the note, slow for long papers.")
      .addDropdown((d) => d.addOption("link", "Link (fast)").addOption("embed", "Embed (slower)")
        .setValue(s.display).onChange(async (v) => { s.display = v; await this.plugin.saveSettings(); }));
    new Setting(containerEl)
      .setName("Python")
      .setDesc("Leave empty to detect it (Homebrew, Anaconda, Miniconda, system). Or give the full path, e.g. /opt/homebrew/bin/python3.")
      .addText((t) => t.setPlaceholder("auto").setValue(s.pythonPath)
        .onChange(async (v) => { s.pythonPath = v.trim(); await this.plugin.saveSettings(); }));
    new Setting(containerEl)
      .setName("Zotero data folder")
      .setDesc("Leave empty for ~/Zotero. Change it if you moved Zotero's data directory.")
      .addText((t) => t.setPlaceholder("~/Zotero").setValue(s.zoteroDir)
        .onChange(async (v) => { s.zoteroDir = v.trim(); await this.plugin.saveSettings(); }));
    new Setting(containerEl)
      .setName("Zotero import command")
      .setDesc("The Zotero Integration command to run first. Default: the \"Paper note\" import format.")
      .addText((t) => t.setValue(s.importCommand)
        .onChange(async (v) => { s.importCommand = v.trim(); await this.plugin.saveSettings(); }));
  }
}
