---
name: shaping
description: "Decide where to divide something and what each part promises: modules, business domains, team decision rights, work, documents. Input: elements and relations, or the thing itself. Output: units with one responsibility each and the contracts between them. Not for editing inside one unit."
---
# Shaping

Design units. A responsibility is one reason to change and the rules it protects. A boundary keeps that reason from leaking out; units deal with each other only through contracts.

- **Input:** elements and their relations, or the thing to divide. Elements missing: list the few you need and mark guesses; do not stop to ask for them.
- **Output:** units, each with one responsibility and what the others can rely on; then what is still undecided.

## Steps
1. Read `../../lenses/README.md` (and `.agents/lenses/README.md` if the repository has one), then only the lens for this subject. Follow its starting point and its order. No lens fits: divide by reason to change.
2. Check the result with `partitioning-responsibilities.md`: each responsibility in exactly one unit, each condition checkable inside one unit. For a condition no single unit can check, decide which one answers for it. Across a network or between people, walk the late, repeated and missing message through the contract, and settle what breaks.

## Not this skill
- Finding the elements when the request itself is vague.
- Budget, people, time, or whether the work is worth doing.

## Rules
- Things with different reasons to change go in different units, documents included.

## What to give back
The steps above are for your thinking; the person reads the division.

1. The division in one sentence, answering the question as asked. Keep what they already fixed: one page stays one page, three people stay three people.
2. Each part: what it decides or does, and what the others can rely on. For software, the operations, their results and their failures, concrete enough to implement.
3. The gaps the checks found, one line each, with how you settled them. Say nothing about checks that passed.
4. What would change the division, and the one or two facts only they know.

Use their words. "Unit", "hides", "invariant" and "contract" appear only if they used them. One table at most unless the subject is an interface. No more parts than the people or the work can carry.

Never mention this skill, a lens, or a checklist in the answer; use their content.
