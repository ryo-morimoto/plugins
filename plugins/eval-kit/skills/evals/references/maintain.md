# Maintain the eval set

Profiles: `references/profiles.md`.

1. Run `python3 <skill>/scripts/eval_stats.py discrim <results of recent versions...>`.
   - Passes in every version → move to `suite: regression`.
   - Fails in every version → run `audit.md` checks 1-2 on it.
   - Splits across versions → keep in capability.
2. Run `eval_stats.py rate <results>`. Report pass^k where every run must succeed, pass@k where one success is enough.
3. Add cases only for failure modes from new production traces that have no case yet (`create.md` steps 3-6).
4. If the next run's estimate exceeds `max_tokens_per_run`, drop easy and near-duplicate cases, reduce trials, or stop early with a pre-set rule.
5. Standard and rigorous: recalibrate LLM judges against fresh human labels every 2-4 weeks (`audit.md` check 4).
6. After changing a prompt, measure on `suite: holdout` once at the end.
7. Record new findings from these results in `evals/hypotheses.yaml` with `status: hypothesis` and tag the cases (format: `references/case-schema.md`). For existing entries with `status: hypothesis`, run the `confirm` step and set `confirmed` or `rejected`.
