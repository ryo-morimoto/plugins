---
name: entrusting-changes
description: "Entrust changes in a repository to AI while the person keeps control: agree on a line drawn from what would hurt, make it hold when changes land, then widen it or take it back on the record. Use when the user asks how much to hand over, what may merge without them, what they must still understand, or wants to widen or tighten that after a clean run or a mistake (どこまで任せてよい、任せる線を引いて、自動で取り込んでよい範囲、何は自分で見るべき、もっと任せたい、任せすぎた). Not for doing the work, reviewing one change, or setting tool permissions."
---
# Entrusting changes

To entrust is to hand over something that stays yours. So entrusting has three parts, and none is done without the next: agree on a line, make it hold, watch what happens and move it.

The line is one file in the repository, `.agents/entrusting.json`. Everything else is made from it with `python3 <this skill>/scripts/entrust.py <command>`; never write those by hand. Format and a full example: `references/line.md`.

| For | Form | Command |
|---|---|---|
| the person | a board: move an event and see how often they would be called; predict, then see what really happens | `board` |
| the working AI | an instruction, given at the start of each session where the line is in place | `brief` |
| each change | sorted into ask, verify or pass, by the line as it was before the change | `check` |
| the next decision | what was entrusted since, what went wrong, how bad the true rate could be | `record` |

Which part is needed: no line yet, agree on one. A line not in place, make it hold. A mistake, a clean run or a new model, move it.

## Agree on a line
1. From the repository's purpose, decisions and past mistakes, list at most ten things that could go wrong, as events the person would recognise: "a finished report for unfinished work", not "the review module".
2. Place each event by two questions. The person may move it afterwards.

   | Tier | Undone? | Noticed? | Guard it needs |
   |---|---|---|---|
   | A | no | - | made impossible, or asked first |
   | B | yes | no | a check before it lands, and some looked at afterwards |
   | C | yes | yes | fast undo |
   | D | nobody is hurt | - | none; fixed when seen |

3. Name the guard each A and B event has today. None, or one that the author of a change can weaken or go around in that same change without anyone noticing, is a gap. If an A event has already happened, report it first, change nothing, leave the exposed words out of every file you make, and go on.
4. Give each event the paths where a change could cause it, and run `check` over past changes. Read the ones it asks about and a few it passes; fix the line where the result looks wrong. If folders moved, start after the move, or add the old paths when too little history is left. An event no change touches is usually a wrong path.
5. Write the prediction cards. Take each answer from a test or a run you have just made, and name it; if nothing can show the answer, leave the card out.
6. Show the board. In the message, only what the board cannot say: the one gap to close first, and anything already gone wrong. The person moves events, chooses predictions, and pastes the board's reply. Put it into the line: `moves` with date and reason, `agreed` with the day. A wrong prediction marks a place to explain before changing it.

Until they answer, keep everything outside the repository.

## Make it hold
Needs the person's word, separately from agreeing on the line.

- Put the line on the default branch. From then on this plugin's hooks give the instruction, and stop a commit, merge or push where the change lands: an A or B event needs a reader who did not write the change, and an A event then asks the person.
- The hooks see only Claude Code sessions that have this plugin. List the other ways a change can land (other tools, other agents, a person's own terminal, the website) and, for each that is used, run `check` there or say it is not covered.
- Close the first gap. Prefer a guard that makes the event impossible to one that asks.

## Move it
Run `record` first.

- A mistake got through: add it to `misses`, move the event up at once, and repair the guard that missed it before widening again.
- Widen only where mistakes are noticed automatically and undone quickly, and only when the person agrees. Five clean changes still allow a failure rate near 45%, twenty-five near 11%. Nothing found is only worth as much as the looking: say who looked.
- A new model is a reason to look again, not to widen.

## Rules
- Tier by event, not by folder: on one screen a colour is D and a wrong status is B. A change that touches several takes the highest. Paths set a floor; an AI may raise a change above it, never lower it.
- A person's approval is not a guard for something they cannot evaluate. Use checks taken from the version before the change, a reader who is not the author, and a way back. The reader answers one thing, whether this change makes the event happen in real use, and reads at most twice; what is left goes to the person. Where the AI works under the owner's own account, say plainly that this is a promise, not a lock.
- Ask the person only what they alone know: what would hurt and what they want. Never to judge code, to rate changes, or for a number of failures they would accept.
- Every stop that reaches the person is a cost. Say how many the line adds. A line that asks often gets approved unread: close an A event by machine, narrow its paths, or narrow the risky part itself before adding a stop.
- Understanding is separate from approval. Name at most three behaviours the person must be able to predict because later decisions rest on them. Before a large change there, they predict the result, then it is run and compared.

Never mention this skill in the answer.
