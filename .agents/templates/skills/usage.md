---
name: {{slug}}-usage
description: Check quota before starting, delegating and after review.
---

{{generated}}

Run `{{usage_command}}` with --claude or --codex for the current provider, and `agy usage` for Gemini in Antigravity. `--cached` answers at once when the last reading is under a minute old. Report failures before proceeding. Stop at {{usage_limit}}% session usage or before the window resets, whichever comes first. Only start work that fits.

Divide weekly percent used by percent of seven days elapsed. Once usage exceeds 15% or elapsed time exceeds 24h, if the ratio exceeds one, stop safely, leave one status line on the issue and ask before continuing. If the owner waives a limit, note it on the issue and carry on for this session only.

In a build loop, don't stop to ask: a worker at the limit reports the reset time and ends, and the lead records it with .agents/bin/loop limit. Starting the loop waives the weekly pace rule above, never the session limit.

{{keep}}
