---
name: {{slug}}-quick
description: Draft a whole follow-up milestone in one pass, from a few lines of scope to one page the owner approves. Use when the owner wants a quick milestone on a project that already has a merged spec and design. Use {{slug}}-define for a new project or a hard-to-reverse change.
---

{{generated}}

The owner writes a few lines, reads one page and says go. Everything between is yours, without stops. You are the integrator for this milestone.

## Does it fit?

Read the scope, the spec, the design, accepted ADRs, open issues and the code it touches. Use {{slug}}-define instead, and say which point decided it, if the work needs any of these:

- a hard-to-reverse choice without an accepted ADR, such as a new stack part, data store or public contract
- {{#ui}}a new look or feel, which needs a prototype{{/ui}}{{^ui}}a first user interface{{/ui}}
- client sign-off on the changed spec
- a project without a merged spec and design

If only part of the scope does, draft the rest here and list that part as left out.

## Ask what is unclear, not whether you are right

There is no limit on questions. Ask each time you are unsure and the answer changes what gets built.

- **Look first.** Don't ask what the scope, spec, ADRs, clarify log, issues or code already answer.
- **Clarify, don't confirm.** Never ask the owner to repeat or approve something they said, and never ask the same thing in other words. "Should cancelled orders keep their invoice?" is a question. "You want invoices, correct?" is not.
- **Say what you suggest and why**, and draft on that suggestion, so the owner only answers where they disagree.
- **Nothing sensible to suggest?** Ask those questions together before drafting, and wait. Everything else goes on the page.
- **Never hide a doubt** as an assumption. An assumption is something you have good reason to believe; name the reason.

## Draft in one pass

1. In a linked worktree, change the spec first: new or changed EARS criteria with FR/NFR IDs, and Out of scope. Update `docs/design.md` where it changes. Run the clarify pass on your own draft, and compare it with the design and tasks as [Plan](../{{slug}}-define/plan.md) says.
2. Write the tasks by the rules in [Plan](../{{slug}}-define/plan.md): a day or less, verb, requirement IDs, criteria, main files, boundaries, blockers, and a live check and a gate task last. If the work replaces something or depends on how much it is used, fill in those tables from docs/requirements.md too, in the project's spec (Lite: README.md). Each keep, change or drop the owner hasn't decided goes on the page as a question. Don't create a milestone or issues yet.
3. Open a pull request with the spec and design changes, labelled needs-owner. Its description is the page below. Put the full tasks in one comment on it. Take it through {{slug}}-review while the owner reads.

**The page.** Nothing else goes in the description. Plain words, short enough to read on a phone:

1. **Result:** what will work when this is done, in two or three sentences.
2. **Questions:** numbered, most expensive to get wrong first, each with your suggestion.
3. **Assumptions:** riskiest first, each with its reason. Mark those that are hard to undo.
4. **Left out.**
5. **Tasks:** one line each, in waves, with what the owner must supply.
6. **Reply:** "go" accepts the suggestions, except for keep, change or drop, which each need an answer. It also merges this pull request and creates the milestone and issues, once no other milestone is open, being released or ahead of it. "go and loop" also starts the build loop.

When the owner replies, follow [after-reply.md](after-reply.md). Create nothing before that.

{{keep}}
