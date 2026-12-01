---
name: distilling
description: Before handing over a document people or agents act on (spec, policy, runbook, doc, README, skill), check it with this skill's script and fix it until it passes.
---

# Distilling a document

The script decides pass or fail, not the writer.

1. Write the purpose P (reader × task × decision) and 5–10 questions Qₚ, each with exactly one answer in the source.
2. Build the ledger (format: docstring of `scripts/check_doc.py`; terms: `references/evaluation.md`). When possible, have an agent that did not write the document build it.
3. Run `python3 scripts/check_doc.py doc.md --ledger ledger.json --out-dir OUT`. Fix `fail_reasons` and rerun after every edit until `verdict` is `pass`. Never override the verdict.
4. Look at the PNG. Write "unverified" for anything you could not check.

Return the document as a file, with `verdict`, J, lint counts, `lint_waivers`, `open_items` with closing conditions, and what is unverified.
