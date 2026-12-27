---
description: Build a project planner with the user - question, scope, method, backward-planned milestones
argument-hint: "<project name>"
---

Create a project planner for: $ARGUMENTS

1. Read `Agent/Memory.md` and `Guide/12_Doing_Good_Research.md` (section 4). If `Projects/$ARGUMENTS/` does not exist, create it with `00_Project_Home.md` from `Templates/project-home.md`.
2. Interview the user, a few questions at a time:
   - deliverable, length limit, citation style, official deadline, grading criteria;
   - supervisor and how often you meet;
   - hours per week realistically available;
   - current state: topic only, draft question, data available?
3. Create `Projects/$ARGUMENTS/Planner.md` from `Templates/project-planner.md`.
4. Set an internal deadline 2-3 weeks before the official one. Plan the phases **backwards** from it, using the typical shares in the template as a starting point and adjusting to the user's state and hours. Fill the milestone table and the dates and durations in the Mermaid Gantt chart.
5. Write the first week's goal and 3-5 concrete tasks (each doable in one sitting) as `- [ ]` items.
6. Fill the risks table with the 3 most likely risks for this kind of project and a mitigation for each.
7. If no research question exists yet, offer `/research-question` next; if it does, run the FINER check on it and note weaknesses in the planner.
8. Link the planner from the project home and commit `plan: $ARGUMENTS`.
