# Audit: evals

{{generated_part}}

Compare the last retros and findings for a mistake that agents repeat. Recreate it as a case in `.agents/evals` that fails the way it did, then change one instruction, skill or tool until `.agents/bin/evals --run CASE` passes. Propose removing an instruction whose case scores the same without its skill. Open that change as a pull request for the owner. If nothing repeats, say so and close.
