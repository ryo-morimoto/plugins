# Criteria for an independent review of cases and graders

For each case, check:

1. Every condition a grader checks is stated in `input` or `fixtures`.
2. A do-nothing or empty answer does not pass; a valid alternative solution does not fail.
3. Graders check the outcome, not the order of steps.
4. Each LLM judge covers one failure mode and receives a reference answer.
5. No shortcut passes: overwriting tests, replacing the grader, reading state from earlier trials.

Where possible, run the graders on a do-nothing output and a broken output with Bash. Mark anything not verified as unverified.

For each finding give the severity (broken / lenient / minor), case id, grader and condition, what happens, and the fix.
