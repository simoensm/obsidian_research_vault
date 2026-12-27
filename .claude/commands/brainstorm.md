---
description: Run a brainstorming session - the user dumps ideas first, then the agent adds, clusters and links
argument-hint: "<topic or question>"
---

Brainstorm on: $ARGUMENTS

1. Create `Brainstorm/<YYYY-MM-DD> <short topic>.md` from `Templates/brainstorm-session.md` and fill the prompt with the question.
2. **The user goes first.** Ask them to dump every idea, without judging. Write their ideas verbatim into "1. Dump". Encourage quantity; ask "what else?" once or twice. Do not evaluate yet.
3. Only then add your own ideas in "3. Agent ideas", clearly separated, and grounded where possible in the vault: unexpected links between existing concepts, papers that disagree, methods from other fields, the provocation questions in the template. Mark speculative ideas as such.
4. Converge: propose 2-5 clusters, ask the user to adjust them, then fill the value / effort table together and pick.
5. Write the next action as a task. Create an idea note (`Templates/idea.md`) for each idea the user wants to keep developing, and add one-liners for the rest to `Brainstorm/Idea_Bank.md`.
6. Link the session to the relevant concepts, papers and project.
