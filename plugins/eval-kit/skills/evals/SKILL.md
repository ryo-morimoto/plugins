---
name: evals
description: Set up, create, audit and maintain evals for an LLM app, agent or skill, or prune harness instructions, at a depth that fits the resources you have.
disable-model-invocation: true
metadata:
  version: "0.4.0"
---

# Evals

`/evals [setup|create|audit|maintain|prune] [key=value ...]`

`<skill>` below is the folder of this file; `references/` and `scripts/` are in it.

1. Read `evals/eval.config.yaml` if it exists.
2. Take the step named in the arguments. None named: pick the first that is missing, and say which you picked and why.

| Situation | Step | Read |
| --- | --- | --- |
| No config, or changing what to spend | setup | `references/setup.md` |
| No cases, or new failures without a case | create | `references/create.md` |
| Cases whose graders were never checked, or everything passes | audit | `references/audit.md` |
| Cases exist and results came in | maintain | `references/maintain.md` |
| Removing instructions from a harness | prune | `references/prune.md` |

3. Read only that file, and `references/profiles.md` or `references/case-schema.md` when it points there. Do that step, then name the next one. Do not run the next step unasked.

A question about evals or this skill is answered without changing files.
