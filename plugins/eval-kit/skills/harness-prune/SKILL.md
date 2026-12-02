---
name: harness-prune
description: Use when removing instructions from an agent harness (system prompt, CLAUDE.md, skills, tool descriptions, middleware) and checking nothing regressed, typically after a model upgrade ("prune the harness", "remove scaffolding", "do we still need this instruction").
metadata:
  version: "0.2.0"
---

# Prune the harness

Do not measure absolute scores. Compare before and after on the same cases, paired. Profiles: `${CLAUDE_PLUGIN_ROOT}/skills/eval-setup/references/profiles.md`.

`/harness-prune [targets=...] [confidence=c] [rate=r]` — r is the regression rate the user accepts; defaults come from the config.

1. **Read before running.** Table each instruction: location, duplicates elsewhere, conflicts with other instructions, and cases whose `reason_for` points to it. Merge duplicates into one place, preferably the tool description. Include tools, middleware, memory, and skills as candidates, not only prompt text.
2. **Cases.** For each candidate, write 1-3 cases from the failure that caused it to be added (eval-create steps 3-6).
3. **Sample size.** `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/eval_stats.py bound --confidence c --rate r` gives the number of before-pass pairs needed. Show the token estimate.
4. **Run.** Remove the candidates together. Run before and after at the same time, on the same cases, model, and settings. Do not reuse old results.
5. **Decide.** `eval_stats.py paired before.jsonl after.jsonl --confidence c --rate r`.
   - accept → keep the removal. Write "regression rate < r at confidence c", never "no regression".
   - reject → restore half of the removed group and rerun until the cause is found.
   - undecided → add trials. To stop early, fix the stopping rule before running.
6. Read a few after-transcripts for new conflicts or unwanted behavior, even when results match.
