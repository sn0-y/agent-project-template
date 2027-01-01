# Intake

{{generated_part}}

1. **Complete the Intake issue:** problem, users, why now, track, appetite or none, and priority against other projects. The track is Full if others depend on it, it stores user data or permissions, or it needs more than 5 days.
2. **Ask the setup questions in the same comment:**
   - which review bot is installed
   - whether CI runs on GitHub's machines or the owner's own server
   - which browsers and devices count
   - what the owner must supply
   - whether any names must stay out of the repo. Commit no project text before this answer, and take the names themselves in private.
3. **Challenge the idea** in three to five questions, only where the issue has no good answer yet:
   - What do people do today without it?
   - Which assumption would sink it if wrong, and what is the cheapest way to test that first?
   - What won't get done because of this?
   - What would make the owner stop?

   Say plainly if you think it should be smaller or not built; the owner decides.
4. **Put the answers** in .agents/project.json and AGENTS.md, and label the issue needs-owner. The owner's go or no-go comment closes the phase.
