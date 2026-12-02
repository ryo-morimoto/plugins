---
name: eval-create
description: Use when creating eval cases or a golden dataset for an LLM app or agent, including turning production failures into tests and generating synthetic inputs ("create eval cases", "build a golden dataset", "error analysis").
metadata:
  version: "0.2.0"
---

# Create eval cases

Read `evals/eval.config.yaml` (run eval-setup if missing). Profiles: `${CLAUDE_PLUGIN_ROOT}/skills/eval-setup/references/profiles.md`. File format: `references/case-schema.md` in the same folder.

1. **Error analysis.** Read real traces and write a free-form note on what went wrong in each. Read 30 (lite), 100 (standard), or until no new failure types appear (rigorous), within `human_minutes_per_week`. Do not fix grading criteria before reading outputs; they change as outputs are read.
2. **Failure taxonomy.** Group the notes into failure modes and count them. Show the counts to the user; the user decides what counts as a failure.
3. **Cases.** Write cases per failure mode, within `max_cases`.
   - Include both `should` and `should_not` cases.
   - Pair some passing cases with a `contrast` case: a minimal edit that changes the correct answer.
   - Skip cases that every model passes, near-duplicates, and cases likely leaked into training data.
   - State in `input` or `fixtures` every condition a grader checks.
4. **Synthetic inputs (only if needed).** Define dimensions (feature × scenario × persona), write about 20 combinations by hand, expand with an LLM, and generate inputs only; take outputs from the target system. Verify each input triggers its intended scenario. Do not use synthetic cases to estimate production failure rates.
5. **Graders.** Prefer code checks on the final state, then LLM judges, then humans. One binary LLM judge per failure mode. Grade outcomes, not the path taken.
6. **Reference solution.** Each case needs one that passes all its graders. If none can be written, fix the task or the grader.
