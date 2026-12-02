---
name: eval-audit
description: Use when checking whether eval graders are too lenient or broken, or whether an LLM judge can be trusted ("audit my evals", "is my grader too lenient", "everything passes"). Runs checks scaled to the cost profile.
metadata:
  version: "0.2.0"
---

# Audit graders

LLM judges pass correct outputs reliably but miss incorrect ones. Check that outputs which should fail do fail. Profiles: `${CLAUDE_PLUGIN_ROOT}/skills/eval-setup/references/profiles.md`.

| Check | lite | standard | rigorous |
| --- | --- | --- | --- |
| 1. Reference solution passes every grader | yes | yes | yes |
| 2. A do-nothing agent (empty answer, no actions) fails | yes | yes | yes |
| 3. Deliberately broken outputs fail | – | 5 | 10% of cases |
| 4. Judge TPR and TNR against human labels | – | yes | yes |
| 5. Contrast pairs split (one passes, one fails) | – | where pairs exist | every failure mode |
| 6. Review by an agent that did not write the cases | – | – | eval-grader-auditor |

1. Checks 1-2: list any case where the reference fails or the do-nothing agent passes as broken, and exclude it. A case at 0% points to the task or grader first, not the agent.
2. Check 3: inject one known defect per output (altered number, removed required step, ignored instruction). Also apply a meaning-preserving change; it must still pass. Report which grader condition let each defect through.
3. Check 4: run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/eval_stats.py judge <labels.jsonl> --judged-rate <p>`. Report TPR and TNR, not raw agreement. With fewer than about 60 labels, say the interval is too wide to rely on. If TNR is low, apply in order: give the judge a reference answer; split the judge by failure mode; add expert critiques as few-shot examples; treat an output as suspect if any of several judges fails it.
4. Check 6: give the agent only `evals/cases/` and `evals/graders/`.
5. Return a table: check, cases checked, broken cases, grader holes, fixes made.
