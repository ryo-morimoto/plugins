---
name: "sizing-upfront-design"
description: "Decide how much design, definition, research or planning to do before acting, and when to stop. Use when starting or extending a design doc, framework, taxonomy, standard adoption or re-plan, or when the user says 設計しすぎ, 進んでいない, 完璧主義, 前に進めたい, even if they only ask for more research or structure."
---

# Sizing upfront design

Decide how much design, definition, research, or planning a piece of work gets before acting, and end it on time. High standards stay. What changes is the condition for first showing the work to someone.

The test behind every rule here: **does this step return evidence from outside the author's head?** A page someone else reads and decides from, an agent run, a prototype, a test: yes. A taxonomy, glossary, framework, or adopted standard polished alone: no.

Reply in the user's language.

## What to do

1. Ask the user to answer the five questions, one line each. Do not answer for the user first: answering is what builds the judgment. If nobody is present, answer from the records and mark each answer as a guess.
2. Check the warning signs against records (Linear, the repository, documents), not memory. Report counts and dates.
3. Say the result once, in three lines at most: design first or build the slice now, the reason, the next step. Then do what the user decides. Do not repeat it on later turns.
4. If design goes ahead, write its stop rule before starting.
5. If the slice goes ahead, define it with "The first slice".

## Five questions

| Question | Action |
|---|---|
| Can this be undone cheaply within a day? | Yes: take a default now and move on. No: continue below. |
| Which failure does this design prevent? | Cannot name one: do not design. |
| Which decision could this analysis change? | Cannot name one: do not analyse. |
| Is building and trying cheaper than planning? | Planning takes longer than the smallest slice: build the slice. |
| For a decision that cannot be undone: were two alternatives compared? | No: compare two, then run a 10 to 15 minute pre-mortem. |

## Warning signs

One is enough to stop and return to the five questions.

1. The plan was revised although nothing new came from reality (a user, an agent run, a test).
2. For several days nobody but the author has read or used the output.
3. What grew this week is layers (frameworks, categories, standards), not outputs that were used.
4. Moving from building to a definition document feels like relief.
5. Only the parts whose method is already known are moving.
6. The design document lists no rejected alternative.

## Stop rules

- A planning time box ends in a decision or an experiment, never in "complete".
- One slice takes hours to two days. Over a week: split it. One slice in progress at a time.
- Do not revise the plan until something has been used.
- Write the kill criterion as a state plus a date, and give another person the right to call it.
- Before ending a session, write the next physical step as one "if X, then I do Y".
- Over the time box: cut scope, do not extend.

## The first slice

- It runs end to end and is used by someone other than the author: a person decides from it, or an agent runs with it.
- Done means "a real case went differently because of it", not "the document exists".
- For agent context (CLAUDE.md, AGENTS.md, skills): start from 3 to 5 real cases where the judgment was wrong or split. Write the minimum that fixes them. Run the agent with and without it and compare. Add a line only after the same mistake appears twice. Prune on a schedule, because nothing gets deleted otherwise.
- Write only what cannot be read from the code: decisions, boundaries, traps. An overview of the repository does not help the agent find files.

## Where more design is right

This skill is for someone who over-searches. On average people stop searching too early, so keep these.

- Hard to change later (database schema, public interfaces, anything sent or migrated): more thought up front is justified.
- The problem itself is unclear: plan by cheap experiments (sketch, prototype, sample), not by definitions.

## How strong the evidence is

Most of this is expert opinion and inference. No validated diagnostic for over-design exists, and no controlled study compares complete design with incremental delivery in knowledge work. Say so when the user asks why.

- Meta-analysis: fear of mistakes correlates with procrastination (r = .23); high standards correlate negatively (r = -.22). [Sirois et al. 2017](https://eprints.whiterose.ac.uk/id/eprint/112533/)
- Single study: agent context files changed behaviour and raised cost by over 20% without a significant gain in success. [Gloaguen et al. 2026](https://arxiv.org/html/2602.11988)
- Survey: small batches go with better delivery. [DORA](https://dora.dev/capabilities/working-in-small-batches/)
- Expert opinion: reversibility (Bezos), risk-driven design (Fairbanks), value of information (Hubbard), fixed time and variable scope (Shape Up), kill criteria (Duke).
- Do not cite: choice overload (mean effect near zero), the Zeigarnik effect, the ceramics-class story, external deadlines improving output (Ariely & Wertenbroch 2002, not replicated).
- Source report: 過剰設計から漸進的な価値提供へ (2026-11-19).

## Cases

The user's own cases outrank citations. One entry each: dates, what happened, which signs fired, what was done, result.

- 2026-11-17 to 11-19, setting up the development context for a product at work: 20 issues created, 0 completed, 10 cancelled or duplicate, the aim re-set once, four standards adopted, no document used by an agent or a teammate. Signs 2 and 3. Done: this skill written. Result: open.

## Add knowledge to this skill

- Record the case first. Add or change a rule only when a case shows the need, and propose it to the user as a skill update.
- Remove a rule when a later case contradicts it, or when it has never fired.
- Fill in "Result" of an open case when it is known.
- Do not polish this skill. Change it only after it has been used.