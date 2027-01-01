---
name: {{slug}}-usage
description: Check quota before starting, delegating and after review.
---

{{generated}}

Run `{{usage_command}}` with --claude or --codex for the current provider, and `agy usage` for Gemini in Antigravity. `--cached` answers at once when the last reading is under a minute old. Report failures before proceeding. Stop at {{usage_limit}}% session usage or before the window resets, whichever comes first. Only start work that fits.

**Weekly pace.** Divide weekly percent used by percent of seven days elapsed. Once usage exceeds 15% or elapsed time exceeds 24h, if the ratio exceeds one, stop safely, leave one status line on the issue and ask before continuing. If the owner waives a limit, note it on the issue and carry on for this session only.

**In a build loop** the pace holds too, but nobody stops to ask. The lead records each reading, and the script works out who rests and until when:

`.agents/bin/loop usage WORKER SESSION% MINUTES WEEK% MINUTES`

Give percent used, not remaining, and the minutes until each window resets. Claude, the lead included, leaves the last {{claude_reserve}}% of its week for the owner. A worker at its session limit reports the reset time and ends; the lead records that with `loop limit`.

**A confirmed reset** is an extra one, outside the normal windows, that the owner or the provider's own announcement gives a time for. OpenAI and Google sometimes give one; Claude usually doesn't. Record it with `loop reset WORKER MINUTES SOURCE`: the weekly pace is waived until it lands, then counts again. Nothing else waives it, and the session limit always stays. Don't go looking for resets, and don't count a rumour.

{{keep}}
