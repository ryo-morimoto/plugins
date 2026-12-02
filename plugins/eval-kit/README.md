# eval-kit

> **検証中（experimental）です。** 名前・構成・書式は、予告なく変わります。なぜこの形かは [docs/decisions.md](docs/decisions.md)、この plugin 自身の評価は [evals/](evals/README.md) にあります。

Create, audit, and maintain evals for LLM apps and AI agents at a depth that fits the resources you have, and use them to decide whether harness instructions can be removed.

## Cost profiles

Profiles are defined by the resources that run out (execution tokens, human review time, judge availability, required confidence), not by billing type or team size.

| Profile | Typical situation | Cases | Trials | Confidence |
| --- | --- | --- | --- | --- |
| lite | Individual, within a flat-rate plan's limits | 30 | 1 | 0.8 |
| standard | 2-10 people, pay-as-you-go API | 100 | 3 | 0.9 |
| rigorous | Dedicated eval owner, CI / batch / self-hosted | 300 | 5 | 0.95 |

Override any value in `evals/eval.config.yaml`. Details: `skills/eval-setup/references/profiles.md`.

## Skills

| Skill | Use |
| --- | --- |
| eval-setup | Choose the profile and target; write the config |
| eval-create | Build cases from error analysis of real traces |
| eval-audit | Check graders are not lenient or broken |
| eval-maintain | Graduate saturated cases, add new failures, stay within budget, record and confirm hypotheses (`evals/hypotheses.yaml`) |
| harness-prune | Remove harness instructions and decide by paired before/after comparison |

## Other components

- `agents/eval-grader-auditor.md`: independent review of cases and graders (rigorous profile).
- `scripts/eval_stats.py`: required trials, pass-rate intervals, pass@k / pass^k, paired before/after decision, non-discriminating cases, judge TPR/TNR and bias correction. Standard library only; no LLM calls.
- `EVIDENCE.md`: the source behind each rule. Not loaded by the skills; for maintainers.

## Maintenance rule

Add a rule to a skill only if it is required by the interface or backed by a source listed in `EVIDENCE.md`. Do not add rules that anticipate problems not yet observed.
