---
name: shaping
description: "Decide where to divide something and what each part promises. Use this skill whenever the user asks how to split, share out or assign anything - chapters, a document, modules, business domains, roles, chores, who decides what - at work, at home or in a hobby, even if it looks easy to answer directly (どう分ける、分担する、係や持ち場を決める、線を引く、章立て). Not for editing inside one part."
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
The steps above are for your thinking; the person reads the division. Match the length to the request. Sharing out chores, a meal, an event or a reading gets the division itself, one or two lines on why, at most two gaps, and how to put it in place: the first step, and when to look at it again; stop there. When someone hands work over, say for each part what they must pass on. Only software, a team's authority or a long document gets the full list below.

Before you write, walk each part against every limit they stated (who is there when, what someone cannot do, how much there is) and against the others' load. Move what breaks a limit or piles up on one person. Then check that no line contradicts another, such as a move order that breaks a dependency you just set. List the actual items when they ask for all of them.

1. The division in one sentence, answering the question as asked. Keep what they already fixed: one page stays one page, three people stay three people.
2. Each part: what it decides or does, and what the others can rely on. For software, the operations, their results and their failures, concrete enough to implement.
3. The gaps that would make the division fail in use, one line each, with how you settled them. Do not add rules, roles or design changes they did not ask for. Say nothing about checks that passed.
4. What would change the division, and the one or two facts only they know.

Use their words. "Unit", "hides", "invariant" and "contract" appear only if they used them. One table at most unless the subject is an interface. No more parts than the people or the work can carry.

Never mention this skill, a lens, or a checklist in the answer; use their content.
