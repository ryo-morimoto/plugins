---
name: shaping
description: "Decide where to divide something and what each part promises: modules, business domains, team decision rights, work, documents. Input: elements and relations, or the thing itself. Output: units with one responsibility each and the contracts between them. Not for editing inside one unit."
---
# Shaping

Design units. A responsibility is one reason to change and the rules it protects. A boundary keeps that reason from leaking out; units deal with each other only through contracts.

- **Input:** elements and their relations, or the thing to divide. Elements missing: list the few you need and mark guesses; do not stop to ask for them.
- **Output:** units, each with a name, one responsibility, what it hides, what it promises, and what it does not promise. For a condition no single unit can check, say which unit answers for it and how a mismatch is found. Then what is still undecided.

## Steps
1. Read `../../lenses/README.md` (and `.agents/lenses/README.md` if the repository has one), then only the lens for this subject. Follow its starting point and its order. No lens fits: divide by reason to change.
2. Check the result with `partitioning-responsibilities.md`: each responsibility in exactly one unit, each condition checkable inside one unit. Across a network or between people, also walk the late, repeated and missing message through the contract.

## Not this skill
- Finding the elements when the request itself is vague.
- Budget, people, time, or whether the work is worth doing.

## Rules
- Things with different reasons to change go in different units, documents included.

Never mention this skill, a lens, or a checklist in the answer; use their content.
