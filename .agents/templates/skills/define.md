---
name: {{slug}}-define
description: Run intake, requirements, design and planning on GitHub, one phase at a time, before build work. Use for a new project, a new milestone, a scope change or a hard-to-reverse decision.
---

{{generated}}

Every step leaves its record on GitHub. The owner decides; you draft, ask and record.

Do one phase, then stop and hand the owner a short list of what to answer, approve or merge. Never draft a later phase early, even when the answers look obvious. Update the phase in the pinned Build gate as each one closes. Don't invent facts, figures or quotes about the owner or their work; ask. Ask as often as you are unsure, but to clarify, never to confirm: look in the spec, the clarify log and earlier answers first, don't ask the owner to repeat something they said, and give each question your suggested answer.

For a follow-up milestone without hard-to-reverse choices, offer {{slug}}-quick.

Read the phase in the Build gate, then only that phase's file:

| Phase | Steps | Ends when |
| --- | --- | --- |
| Intake | [intake.md](intake.md) | The owner comments go or no-go |
| Define | [define.md](define.md) | The spec is frozen by a merged PR |
| Design | [design.md](design.md) | The decisions are accepted{{#ui}} and the prototype approved{{/ui}} |
| Plan | [plan.md](plan.md) | The owner approves the table of waves |

Use needs-owner for every approval. Any later scope change repeats Define first: spec, then{{#ui}} the prototype if the look or feel changes, then{{/ui}} issues, then code. If the owner pulls new work into the open milestone, record it on the Build gate, make the open gate tasks wait for it and print the waves again.

{{keep}}
