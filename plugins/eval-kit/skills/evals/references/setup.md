# Set up evals

`/evals setup [profile=lite|standard|rigorous] [key=value ...]`

1. Read `evals/eval.config.yaml` if it exists; change only what the arguments specify.
2. Set the profile and overrides from the arguments, following `references/profiles.md`.
3. Find `target.run` and the harness files in the repository. Ask only for what is missing.
4. Write the config in the format of `references/case-schema.md`.
5. Name the next skill: no cases → `create.md`; graders not validated → `audit.md`; pruning the harness → `prune.md`; otherwise `maintain.md`.
