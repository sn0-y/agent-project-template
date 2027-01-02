# Plan

{{generated_part}}

Start only when the spec is frozen{{#ui}}, the prototype is approved{{/ui}} and the decisions are accepted. The integrator creates everything here.

**What to create**

- A GitHub milestone per release, with its appetite and due date unless the owner chose none.
- An epic per increment, and a task sub-issue per deliverable.
- Ideas for later become backlog issues without a milestone.

**Each task** takes a day or less, starts with a verb, names requirement IDs, criteria, main files and boundaries, and uses native blocked-by links.

**Order**

1. The scaffold, which proves both gates.
2. A live check: deploy to a test environment and show one real result where its users meet it: a screen, a chat reply, or the output of a command or API call. Each later increment gets one too.
3. Shared parts, then the tasks that use them. Musts come first so Coulds and Shoulds can be cut.
4. With new or changed screens: a task that compares each one with the approved prototype, side by side. The owner sees its pictures before the last pull request to {{default_branch}} is handed over.
5. Gate tasks, which depend on everything they verify, live checks included.

**Needs the owner**

- Label every live check, the first included, needs-owner if the owner must run or approve it or it takes their accounts.
- A migration the owner generates gets one early needs-owner task. The schema and its migration share one pull request to {{default_branch}}, outside any build loop, until the owner has added the migration. Everything that needs it is blocked by that task.
- Owner inputs are needs-owner tasks that block only the final gate task. Agents build with placeholders at the final paths.

**Before the owner approves**

1. Record the open milestone in the pinned Build gate.
2. Run .agents/bin/waves and fix what it lists.
3. Compare spec, design and tasks yourself: every Must has a task or is named as left out, no task builds what the spec or an ADR rules out, and names, limits and errors are the same everywhere. Fix mistakes in the tasks; take a conflict between spec and design to the owner.
4. Give the owner the table from .agents/bin/waves to approve.
