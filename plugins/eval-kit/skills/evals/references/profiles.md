# Cost profiles and knobs

Profiles are defined by the resources that actually run out, not by billing type or team size: execution tokens, human review time, judge availability, and required confidence.

| Knob | lite | standard | rigorous |
| --- | --- | --- | --- |
| Typical situation | Individual, within a flat-rate plan's limits | 2-10 people, pay-as-you-go API | Dedicated eval owner, CI / batch API / self-hosted |
| `max_cases` | 30 | 100 | 300 |
| `trials` | 1 | 3 | 5 |
| `max_tokens_per_run` | 300k | 3M | none (still estimate) |
| `human_minutes_per_week` | 30 | 120 | 480 |
| `confidence` | 0.8 | 0.9 | 0.95 |
| `judge` | code-first; LLM judges unvalidated | same-model | other-model |
| `judge_labels_per_mode` | 0 | 60 (30 pass, 30 fail) | 100-200 |

Override any knob in `overrides`. If no profile is set, use lite and say so.

## Estimate before every run

Estimated tokens = cases × trials × mean tokens per trial (+ judge calls). Measure the mean on a small sample if unknown. If the estimate exceeds `max_tokens_per_run`, do not run; propose cuts: drop easy or near-duplicate cases, reduce trials, or stop early with a pre-set rule.

## Trials needed with zero failures

To claim "failure rate < r with confidence c" after zero failures, n ≥ ln(1−c) / ln(1−r).

| c | r = 10% | r = 5% |
| --- | --- | --- |
| 0.8 | 16 | 32 |
| 0.9 | 22 | 45 |
| 0.95 | 29 | 59 |

`scripts/eval_stats.py bound` computes this.
