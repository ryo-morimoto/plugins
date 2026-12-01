---
name: distilling
description: Write or revise a document people or agents act on (spec, policy, runbook, doc, README, skill) so it holds only the facts its purpose needs, densely structured, and pass a deterministic check before handing it over. Use after placing has put the knowledge in a document.
---

# Distilling a document

**Intent**: The writer carries two loads the reader would otherwise carry: sorting out what does not serve their action, and rebuilding structure from prose in their head. Purpose and plugin-wide principles: `../../references/principles.md`.

## Principles

- **Only what serves the action's questions**: From the purpose P (reader × task × decision), list the questions Qₚ the reader must answer. Write every fact Qₚ needs and nothing else, and nothing undecided. Raise density by adding needed facts, not by thinning text. (Failures: density had to be asked for after the draft; open items were handed over. Research: context files with unneeded content lowered agent success.)
- **Form fitted to task and capacity**: Choose each component by the reader's task (look up, compare, follow, understand, decide), not by looks, and keep interacting elements to about 4 per unit. Prose that people read stays plain natural language. (Research: cognitive fit; working-memory limits.)

Concrete rules derived from these: `references/components.md`.

## Do

1. Write P and Qₚ (5–10 questions, each with one answer in the source).
2. Build the ledger (format: docstring of `scripts/check_doc.py`; terms: `references/evaluation.md`). When possible, have an agent that did not write the document build it.
3. Select facts, then choose components.
4. Run `python3 scripts/check_doc.py doc.md --ledger ledger.json --out-dir OUT`. Fix `fail_reasons` and rerun after every edit until `verdict` is `pass`. Never override the verdict.
5. Look at the PNG. Write "unverified" for anything you could not check.

When improving an existing document, build a ledger for the original with the same Qₚ and compare.

## Return

The document as a file, and a change note: P and Qₚ; chunk → component (reason); facts cut and mechanisms not added; `verdict`, J, and lint counts (before and after when improving); `lint_waivers`; `open_items` with closing conditions; what is unverified.
