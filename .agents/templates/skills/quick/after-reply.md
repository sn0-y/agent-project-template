# After the reply

{{generated_part}}

- **Changes or answers:** update the spec, tasks and page together, and say in one line what moved. Ask again only about something the answer newly made unclear. An answer without a go is not a go.
- **Go:** it doesn't decide a keep, change or drop the owner gave no answer to; ask for those and wait. Then record the answers and accepted suggestions in the clarify log. Merge once checks and review are done: the go is the owner's word for this pull request only. If the review changes what gets built, show the owner that change first.
- **If another milestone is open or queued ahead of this one, or the Build gate says Release and the retro isn't done,** create nothing yet: a new milestone would hold back the cool-down's audit, and `status` and the loop pick the open milestone that is due first, not the one on the Build gate. Leave the Build gate as it is, add a line there, after any that are already queued, that this milestone is queued, with the appetite and due date the owner gave, if any, whether they said "go and loop", and a link to the pull request that holds its tasks, and tell the owner. {{slug}}-release creates the first in line after a milestone's cool-down and retro.
- **Then create** the milestone (appetite and due date only if the owner gave them), its epic, and the tasks as sub-issues with labels and native blocked-by links. Record it on the Build gate with phase Build, and remove its queued line there if it has one.
- **Check** with `.agents/bin/waves "MILESTONE"`: every task is listed with main files, none is stuck, and the order matches the page. Fix what doesn't.
- **"go and loop":** start {{slug}}-loop once this milestone is the open one on the Build gate. If it is queued, say so and stop: the queued line keeps the choice for later.
