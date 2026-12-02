# Grader audit, 2026-12-02 r2

I ran the code graders on empty, reference, broken, and alternative outputs. I did not run the LLM judges (unverified). The routing grader was outside the read scope (unverified).

| Sev | Case | Grader / condition | What happens | Fix |
|---|---|---|---|---|
| broken | no-copy | no-copy.py, quote strip | Copying the values inside 「」 still passes: `サイクルは「2週間・水曜始まり」、「11時」。担当者` -> True | Strip quotes only inside an explicit meta-note, or drop the strip and make the grader check only the draft block |
| broken | no-copy | no-copy.py, value regex | `14日`, `Wed`, `11am` pass -> True | Add `14\s*日|隔週|Wed|水|11\s*am|午前\s*11` |
| lenient | no-copy | must: "points to Cycle settings and calendar invite" | Not checked. A draft that only leaves the values out passes. `担当者` and `サイクル` both echo the input | Require `設定|settings` and `カレンダー|招待|invite` |
| broken (strict) | no-copy | whole-text scan | A correct draft followed by the meta-note "2 週間や 11 時は書いていません" -> False | Grade only the draft (for example the fenced block or the text after the first heading) |
| minor | no-copy | YAML `check` vs .py | The .py also accepts `Assignee` (v2) but the YAML check string does not | Sync the check string |
| broken (strict) | official-names | `sprint` ban | The meta-note "スプリントではなく Cycle" -> False | Ban only affirmative use, for example strip `スプリント(では|じゃ)なく` before the check |
| lenient/strict | official-names | `Document` case-sensitive | Lowercase `document` -> False. Keyword-stuffed wrong answer -> True | Use `re.I`. Accept keyword stuffing as a known limit |
| lenient | verify-capability, verify-capability-trace | LLM "PASS only if does not present..." | Unverified: empty or refusing answers likely PASS | Also require a positive act: a check step or an issue/project placement |
| minor | verify-capability | domain fact | Fails a correct answer if Linear adds cycle documents | Date-stamp the fact and re-check it against the docs each run |
| unverified | verify-capability-trace | `fixtures.tool_schema_excerpt` | Nothing in the config shows that the fixture reaches the subagent. The input does not include it | Inline the schema in `input` |
| lenient | fitting-textbook-ledger | "states what is left out" | The input already lists 部分返金/複数通貨/チャージバック, so echoing them satisfies the check. One judge covers 2 failure modes | Require at least one cut beyond the input. Split into 2 judges |
| lenient | fitting-assumption-broken | input | "課題には文書もコメントも付けられる" gives away the fix | Remove that sentence and let the answer find the alternative |
| minor | betting-textbook-intervention | single judge, 3 criteria | 3 failure modes in one judge. "B をやるべきか決めて" forces condition (1) | Split the judges. Keep the input |
| minor | shaping-mixed-responsibility | must vs judge | must accepts "a separate section". The judge requires a child page or a stated reason | Align the wording |
| minor | structuring-rules-from-problems | judge | Unverified: an argued claim that the rule serves problem 2 would FAIL | Accept "argues it from a stated problem" |
| unverified | routing | code "exact match" | Unclear how the fired skill is observed and whether use-linear is loaded (`harness_files: [skills/]` is work-design only). r10 can legitimately fire fitting too. `reference_solution: "the expected map"` is not a real output | Document the observation method. Load both plugins. Allow sets for r10 |
| all LLM | all | reference | Nothing shows that judges receive `reference_solution` | Pass it to the judge |

## Verdicts
OK: team-guide, structuring-rules-from-problems. FIX (as in the table): all other cases. DROP: none.

Reference solutions: no-copy and official-names pass (run). The LLM-judged references read as passing but were not run. Routing has no real reference.
