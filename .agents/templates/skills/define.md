---
name: {{slug}}-define
description: Run intake, requirements, design and planning on GitHub, one phase at a time, before build work. Use for a new project, a new milestone, a scope change or a hard-to-reverse decision.
---

{{generated}}

Every step leaves its record on GitHub. The owner decides; you draft, ask and record.

Do one phase, then stop and hand the owner a short list of what to answer, approve or merge. Never draft a later phase early, even when the answers look obvious. Update the phase in the pinned Build gate as each one closes. Don't invent facts, figures or quotes about the owner or their work; ask. Ask as often as you are unsure, but to clarify, never to confirm: look in the spec, the clarify log and earlier answers first, don't ask the owner to repeat something they said, and give each question your suggested answer.

For a follow-up milestone without hard-to-reverse choices, offer {{slug}}-quick.

**Intake.** Complete the Intake issue: problem, users, why now, track (Full if others depend on it, it stores user data or permissions, or it needs more than 5 days), appetite or none, and priority against other projects. In the same comment ask the setup questions: which review bot is installed, whether CI runs on GitHub's machines or the owner's own server, which browsers and devices count, what the owner must supply, and whether any names must stay out of the repo. Commit no project text before that last answer, and take the names themselves in private. Put the answers in .agents/project.json and AGENTS.md. Label needs-owner. The owner's go or no-go comment closes the phase.

**Define.** Write the spec in docs/requirements.md (Lite: a Requirements section in README.md): Musts, then Shoulds and Coulds on Full, as EARS criteria under FR/NFR IDs, plus Out of scope. Run a clarify pass on your own draft: list ambiguities, gaps, conflicts and missing edge cases as one numbered Intake comment. Record each owner answer in the clarify log. Freeze the spec through a PR. Full track: the sign-off is an Intake comment linking the merged revision.

**Design.** Write docs/design.md: architecture, data model, interfaces and errors. Each hard-to-reverse choice, the stack first, is a decision issue with context, options, decision and consequences. On owner acceptance label it accepted, add docs/decisions/ADR-NNN-name.md in a PR and close the issue with the link. Then set checks, services and CI steps in .agents/project.json, run .agents/bin/project render and add stack traps to the notes in {{slug}}-verify. Mark browser suites and other heavy checks exclusive. Keep linters and formatters to the source folders, so they don't rewrite the method, skills or issue forms.{{#ui}} Ask which sites or apps the owner likes and why, then build a clickable prototype: the main screen and one inner page, phone and desktop widths, every theme, movement and press feedback included. Get it approved before planning any screen.{{/ui}}

**Plan.** Start only when the spec is frozen{{#ui}}, the prototype is approved{{/ui}} and the decisions are accepted. The integrator creates a GitHub milestone per release with its appetite and due date unless the owner chose none, an epic per increment and a task sub-issue per deliverable. Tasks take a day or less, start with a verb, name requirement IDs, criteria, main files and boundaries, and use native blocked-by links. The scaffold comes first and proves both gates, then shared parts, then the tasks that use them. Gate tasks depend on everything they verify. Owner inputs are needs-owner tasks that block only the final gate task; agents build with placeholders at the final paths. Musts come first so Coulds and Shoulds can be cut. Future ideas become backlog issues without a milestone. Record the open milestone in the pinned Build gate, run .agents/bin/waves and give the owner that table to approve.

Use needs-owner for every approval. Any later scope change repeats Define first: spec, then{{#ui}} the prototype if the look or feel changes, then{{/ui}} issues, then code. If the owner pulls new work into the open milestone, record it on the Build gate, make the open gate tasks wait for it and print the waves again.

{{keep}}
