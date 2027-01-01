# Audit: tests

{{generated_part}}

Remove tests that waste time. Get a baseline: total time, and which tests fail without a code change, from repeated runs and the last 30 days of CI. Keep every test that caught a real mistake. Delete or trim tests that can't fail, repeat what the types prove, test the framework, or check that a removed feature is gone. Fix the cause of a flaky test that guards something real. Never weaken one that covers an acceptance criterion.
