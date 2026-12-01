# Concrete rules

Each rule names the principle it comes from: **Q** = only what serves the action's questions, **F** = form fitted to task and capacity (`../SKILL.md`), **1** = one fact, one place (`placing`), **S** = faithful to the source (`../../../references/principles.md`).

## Content

- **Q** Cut a fact no question in Qₚ uses, even if true, or replace it with a link. Build Qₚ to cover every task of the reader, or needed facts get cut too.
- **Q** Do not hand over open items, TBDs, blank values, drafts, or "(tentative)". Have the user decide, or move work to an issue. Items that must stay get a closing condition in `open_items`.
- **1** Write the "who" of a rule as a role name, and map people to roles in one table only.
- **1** Use one term per concept, and state each fact in one place.
- **1** Document metadata (status, approval, review date) sits on the first line; the check enforces it.

## Compression

- **F** Compress through structure, merging, and abstraction; stop before readability drops. Do not drop particles, stack nominalizations, or write telegraphically (token compression is only for input that only an LLM reads).
- **F** Important facts first. No preambles, no words that only decorate.
- **F** In documents for experts, do not repeat a diagram's content in prose.

## Components

- **F** Write causes, reasons, and trade-offs as paragraphs (bullets lose the "why" and the "but"). Do not structure parallels of 2–3 items or flows of 3 steps or fewer.
- **F** One kind per chunk (procedure, structure, concept, principle, fact, classification). Labels inside the diagram, explanations next to it; never "see the table above". Do not collapse information the main task needs.
- **S** Check every diagram against the source in both directions (no missing elements, reversed arrows, or invented relations). Give it a text alternative with `accTitle:` and `accDescr:`; never carry meaning by color alone.

| Component | Use for |
|---|---|
| If-then table | Condition → result; two-axis conditions as rows × columns |
| Comparison table | Items × criteria; add new facts as columns, not paragraphs |
| Small multiples | Same-shaped tables or diagrams side by side |
| Numbered list | 4 or more steps, or steps whose order matters |
| State diagram + transition table | States and transitions |
| Flowchart | Branching without state |
| Sequence diagram | Order of exchanges between actors |
| Chart | Quantities by position or length on a common axis |
| Callout | Only warnings whose miss causes an incident; a few per document |
| Collapsible section | Secondary information |
| Heading | Conclusion or question in the first two words |
| Layout | Relations by proximity, alignment, enclosure |
| Shared sentence | A column with one value in every row becomes a sentence above the table |
| Micro/macro | The whole first, details on the same page |
| Paragraph | Argument and introduction |

## Notation

- **GFM**: callouts `> [!NOTE|TIP|IMPORTANT|WARNING|CAUTION]`; diagrams in ```` ```mermaid ````.
- **Linear**: callouts as in GFM (color and icon are lost); collapsible `+++ Title` … `+++`; no math, columns, or footnotes.
- **S** When rewriting, reread first and keep the user's manual edits: wording, `<!-- linear:table-colwidths -->`, inline comment anchors.
