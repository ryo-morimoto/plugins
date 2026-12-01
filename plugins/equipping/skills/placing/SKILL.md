---
name: placing
description: Decide where each piece of knowledge lives (nowhere, a tool field, a check, the conversation, or a document) before writing or changing it, or when someone proposes a new record, role, or process. Run before distilling.
---

# Placing knowledge

**Intent**: Cut upkeep and errors that come from copies drifting apart and from knowledge kept where nobody looks or where it costs more than it saves. Purpose and plugin-wide principles: `../../references/principles.md`.

## Principles

- **One fact, one place**: Each fact lives where it changes. Everything else links to it, even as a summary. (Failure: a copied project table drifted from Linear. Research: single sourcing, handbook-first SSoT.)
- **Lowest-total-cost place**: Pick the place where create + maintain + use × uses + errors is lowest. A document is the most expensive place to keep a fact current. (Research: EPSS moment of need, poka-yoke, context files that raised agent cost by over 20% without raising success.)

## Decide

For each piece of knowledge, take the first row that fits.

| The knowledge | Place |
|---|---|
| Readers can infer it from what is already there | Nowhere |
| A fact per item that changes (owner, status, dates, members) | The tool's field, linked from anywhere else |
| A machine can decide it | A check (script, hook, lint) |
| Needed once, or settled in one exchange | The conversation |
| Reasoning, used often, slow to change | A document → `distilling` |

When nothing fits, or a new record, role, or process seems needed, do not create it: ask the user in the reply.

## Return

A table: knowledge → place → reason (the row it matched). Hand only the "document" rows to `distilling`.
