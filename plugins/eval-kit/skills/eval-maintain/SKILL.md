---
name: eval-maintain
description: Use when reviewing an existing eval set on a schedule, after model or prompt changes, or when eval cost exceeds budget ("maintain evals", "prune eval cases", "refresh the eval set").
metadata:
  version: "0.3.0"
---

# Maintain the eval set

Profiles: `${CLAUDE_PLUGIN_ROOT}/skills/eval-setup/references/profiles.md`.

1. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/eval_stats.py discrim <results of recent versions...>`.
   - Passes in every version → move to `suite: regression`.
   - Fails in every version → run eval-audit checks 1-2 on it.
   - Splits across versions → keep in capability.
2. Run `eval_stats.py rate <results>`. Report pass^k where every run must succeed, pass@k where one success is enough.
3. Add cases only for failure modes from new production traces that have no case yet (eval-create steps 3-6).
4. If the next run's estimate exceeds `max_tokens_per_run`, drop easy and near-duplicate cases, reduce trials, or stop early with a pre-set rule.
5. Standard and rigorous: recalibrate LLM judges against fresh human labels every 2-4 weeks (eval-audit check 4).
6. After changing a prompt, measure on `suite: holdout` once at the end.
7. Record new findings from these results in `evals/hypotheses.yaml` with `status: hypothesis` and tag the cases (format: `references/case-schema.md` in eval-setup). For existing entries with `status: hypothesis`, run the `confirm` step and set `confirmed` or `rejected`.
