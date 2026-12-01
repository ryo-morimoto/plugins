# Evaluation function J

Rank versions by counting facts, not by impression. Qₚ is the set of questions from the purpose; R is the set of atomic facts (short sentences carrying one piece of information) needed to answer Qₚ; A is the set of atomic facts in the document. `../scripts/check_doc.py` computes every term from the ledger.

| Term | Definition | Target |
|---|---|---|
| Fidelity F | Share of A supported by the source | = 1 (gate) |
| Coverage C | Share of Qₚ answerable from the document alone | = 1 (gate) |
| Additions N | Records, roles, or processes the source does not establish, including ones written as open items, proposals, or TODOs | = 0 (gate) |
| Relevance P_rel | Share of A needed by at least one question | → 1 |
| Duplication U | Share of facts that appear a second time or later (a diagram's text alternative is exempt) | 0 |
| Local load L | Maximum facts in one sentence, cell, list item, or diagram label, and its ratio to the median | Max about 4 |
| Density ρ | Needed facts ÷ screens (also per 1,000 displayed characters) | Higher than before |
| Position V | Share of R shown on the first screen | Maximize |

Failing a gate fails the document. Among passing versions, compare P_rel, U, L, then ρ and V. Length itself is not scored.

Besides J, the script fails the document on open items (未決, TBD, a blank "-", drafts, "(tentative)") without a closing condition in `open_items`, on document metadata outside the first line, on broken tables, Mermaid errors, or overflow, and on wording findings beyond `lint_waivers`.

## Wording findings (Japanese documents)

Fix only the flagged point, and only for words that carry no fact or passages that confuse readers. Do not break a chosen component for findings such as the bullet ratio; record kept findings in `lint_waivers` with a count and reason. After fixing, run `bash ../scripts/jplint.sh diff before.md after.md` to catch changes in numbers, negation, and hedging. Set the document type with `DOC_TYPE` (default formal).
