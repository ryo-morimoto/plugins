# Evidence for each rule

Each rule in the skills is either required by the interface (profiles, file contract, modes) or backed by a source below. Remove a rule if its source no longer supports it.

| Rule | Skill | Source |
| --- | --- | --- |
| Error analysis on real traces before metrics; ~30 self-read, ~100 traces, until saturation | create | Hamel Husain & Shreya Shankar, LLM Evals FAQ (hamel.dev/blog/posts/evals-faq) |
| Criteria change as outputs are read; do not fix them first | create | Shankar et al., Who Validates the Validators? (arXiv 2404.12272) |
| A domain expert decides what counts as a failure | create | Evals FAQ |
| Include should and should_not cases | create | Anthropic, Demystifying evals for AI agents |
| Contrast cases (minimal edits that flip the answer) | create, audit | Gardner et al., Contrast Sets (arXiv 2004.02709) |
| Drop easy, near-duplicate, contaminated cases | create, maintain | Gupta et al., SMART Filtering (NAACL 2025) |
| State every graded condition in the task | create, auditor | Anthropic, Demystifying evals; Agentic Benchmark Checklist (arXiv 2507.02825) |
| Synthetic data: dimensions, ~20 hand-written tuples, inputs only, verify triggers, not for failure rates | create | Evals FAQ; Hamel Husain, Field Guide |
| Code graders first, then LLM, then human; grade outcomes not paths | create, auditor | Anthropic, Demystifying evals |
| One binary judge per failure mode | create, auditor | Evals FAQ; Hamel Husain, LLM-as-a-Judge guide |
| Reference solution per case; 0% points to task or grader first | create, audit | Anthropic, Demystifying evals; Terminal-Bench 2.0 (arXiv 2601.11868) |
| Do-nothing agent must fail | audit | Agentic Benchmark Checklist; Terminal-Bench 2.0 |
| LLM judges miss incorrect outputs (TPR > 96%, TNR < 25%) | audit | Jain et al., Beyond Consensus (arXiv 2510.11822) |
| Report TPR and TNR, not raw agreement; ~60 labels minimum | audit, profiles | Hamel Husain, LLM-as-a-Judge guide; Evals FAQ |
| Bias-corrected pass rate θ = (p + TNR − 1)/(TPR + TNR − 1) | audit, script | Lee et al., How to Correctly Report LLM-as-a-Judge Evaluations (arXiv 2511.21140) |
| Give the judge a reference answer | audit | No Free Labels (arXiv 2503.05061) |
| Expert critiques as few-shot raise agreement | audit | Hamel Husain, Field Guide |
| Treat as suspect if any judge fails it (minority veto) | audit | Beyond Consensus |
| Inject known defects into passing outputs | audit | muteval / evalmut (mutation testing for evals) |
| Review by an agent that did not write the cases | audit | Interface (rigorous profile); Who Validates the Validators? |
| Graduate always-pass cases to regression | maintain | Anthropic, Demystifying evals |
| pass@k vs pass^k by use case | maintain, script | Anthropic, Demystifying evals; τ-bench |
| Recalibrate every 2-4 weeks; holdout measured once | maintain | Evals FAQ |
| Find duplicate and conflicting instructions; merge into tool descriptions | prune | Claude, The new rules of context engineering for Claude 5 generation models |
| Tools, middleware, memory are prune candidates too | prune | Agentic Harness Engineering (arXiv 2604.25850) |
| Paired comparison on the same cases | prune, script | Anthropic, A statistical approach to model evaluations; Measuring all the noises of LLM evals (arXiv 2512.21326) |
| n ≥ ln(1−c)/ln(1−r) with zero failures | prune, profiles, script | Standard binomial bound |
| Early stopping needs a pre-set rule | prune, maintain | Stop Guessing When to Stop Testing (ACL Findings 2026) |
| Read transcripts even when scores match | prune | Anthropic, Demystifying evals |
| Record unconfirmed findings in evals/hypotheses.yaml; do not act on them until confirmed | maintain, case-schema | Interface (user request, 2026-12-02) |
