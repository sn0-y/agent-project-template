---
name: {{slug}}-converge
description: Compare the finished code with the whole spec and turn every gap into a task. Use before a milestone's final gate task, or when the owner asks whether the code still matches the spec.
---

{{generated}}

Tasks can all pass while the milestone still misses something. Here the spec and the code are the evidence; closed issues, ticked boxes and pull request descriptions are not.

1. Read docs/requirements.md (Lite: README.md), docs/design.md and the accepted ADRs at the frozen revision. Take the criteria this milestone covers, and any earlier ones its changes can reach. Leave out what the owner cut or moved to a later milestone.
2. For each criterion, find the code that does it and the test or recorded observation that shows it. Then look the other way: behaviour users can reach that no criterion asks for.
3. Comment a table on the epic: requirement ID and criterion, where in the code, evidence, result. Results are **MET**, **PARTIAL**, **MISSING**, **CONTRADICTS** and **NOT IN SPEC**. Code without evidence is PARTIAL.
4. Turn the gaps into work, without fixing them here. PARTIAL, MISSING and CONTRADICTS become `task` issues in the open milestone with criteria, main files and boundaries, and block the final gate task; search for an existing issue first. NOT IN SPEC is a question for the owner: add it to the spec or remove it.
5. Run it again once those tasks have merged, on the criteria that had gaps and what the fixes touched. It is done when everything is MET and the owner has answered every NOT IN SPEC. If the same gap is still there after two rounds, stop and ask the owner.

{{keep}}
