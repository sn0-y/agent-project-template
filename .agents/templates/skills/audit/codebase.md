# Audit: codebase

{{generated_part}}

Find code nobody needs: wrappers that do nothing, comments that repeat the code, support for old versions nobody uses, handling for cases that can't happen, the same logic written more than once. Start with the files changed most since the last audit. For each finding, try to prove that the code is needed before you call it waste. Report real bugs you meet as bug issues.
