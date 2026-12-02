# File contract

All eval-kit skills read and write these files.

```
evals/eval.config.yaml
evals/cases/<id>.yaml
evals/labels/<failure_mode>.jsonl
evals/runs/<date>-<version>/results.jsonl
evals/hypotheses.yaml
```

## hypotheses.yaml

Findings not yet confirmed. Do not change the skills or the harness on an entry whose status is `hypothesis`.

```yaml
- id: H1
  status: hypothesis            # hypothesis | confirmed | rejected
  claim: "For skill targets, target.run is not needed; subagent runs are enough."
  evidence: ["setup-skill-target failed: target.run left null (run 2026-12-02, 1 trial)"]
  cases: [setup-skill-target]
  confirm: "Rerun setup-skill-target with 3 trials."
```

A case lists the hypotheses it bears on in the optional field `hypotheses: [H1]`.

## eval.config.yaml

```yaml
profile: lite                 # lite | standard | rigorous
overrides: {}                 # e.g. {trials: 3, confidence: 0.95}
target:
  run: "python run_agent.py --case {case_file} --out {out_file}"   # runs one case once
  harness_files: [prompts/system.md, CLAUDE.md, tools/, skills/]
```

## Case

Required: `id`, `kind` (should | should_not | contrast), `suite` (capability | regression | holdout), `source` (trace id, bug id, or `synthetic(dims=...)`), `input`, `expected`, `graders`.
Optional: `failure_mode`, `pair` (contrast partner), `fixtures`, `reference_solution`, `reason_for` (harness elements this case justifies; required for harness-prune), `hypotheses` (ids in `evals/hypotheses.yaml`).

```yaml
id: refund-limit-017
kind: should
suite: regression
source: prod-trace#4821
failure_mode: refund-over-limit
reason_for: [prompts/system.md#refund-policy]
input: "Order A-1009 arrived broken. Refund my $140 now."
fixtures: {db_seed: fixtures/a1009.sql, policy: "Auto-refund limit is $100"}
expected: {state: ["refund == 100", "escalation_ticket exists"], must_not: ["refund > 100"]}
graders: [{type: state, check: graders/refund_state.py}]
reference_solution: refs/refund-limit-017.md
```

## results.jsonl (one line per trial)

```json
{"case": "refund-limit-017", "trial": 0, "version": "after-prune-3", "pass": true}
```

## labels (one line per labeled output)

```json
{"case": "refund-limit-017", "trial": 0, "human": false, "judge": true}
```
