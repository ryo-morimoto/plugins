---
name: eval-setup
description: Use when starting evals for an LLM app or AI agent, or when changing how much to spend on them ("set up evals", "eval budget", "create eval.config"). Picks a cost profile (lite / standard / rigorous) and writes evals/eval.config.yaml.
metadata:
  version: "0.2.0"
---

# Set up evals

`/eval-setup [profile=lite|standard|rigorous] [key=value ...]`

1. Read `evals/eval.config.yaml` if it exists; change only what the arguments specify.
2. Set the profile and overrides from the arguments, following `${CLAUDE_PLUGIN_ROOT}/skills/eval-setup/references/profiles.md`.
3. Find `target.run` and the harness files in the repository. Ask only for what is missing.
4. Write the config in the format of `references/case-schema.md`.
5. Name the next skill: no cases → eval-create; graders not validated → eval-audit; pruning the harness → harness-prune; otherwise eval-maintain.
