---
name: {{slug}}-debug
description: Find the cause of a bug, failing check or unexpected behaviour before changing code. Use when something fails and the cause isn't already proven.
---

{{generated}}

No fix before you can say what causes it and show why.

1. **Reproduce it.** Read the whole error and find the smallest steps that fail every time. If it only fails sometimes, collect more evidence; don't guess.
2. **Find where it starts.** Check recent changes, compare with similar code that works, and follow the wrong value back to where it first appears. With several parts involved, log what goes into and out of each one, once, to see which one breaks. Never log secrets or user data.
3. **Test one theory at a time.** Write down "X causes this because Y", then make the smallest change or measurement that could prove it wrong. If it was wrong, undo the change before the next theory.
4. **Fix the source, not the symptom.** Search for everything else that uses the faulty code and check it too. Change only what the cause needs.
5. **Prove it** as {{slug}}-verify asks for a bug fix.

After three failed fixes, stop: the design may be wrong. Comment on the issue with what you tried and what each attempt showed, and ask the owner; in a build loop, report it to the lead. If the cause is outside the project, record the evidence and handle the failure clearly.

{{keep}}
