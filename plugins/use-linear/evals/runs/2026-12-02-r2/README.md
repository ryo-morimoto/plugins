# 2026-12-02 r2（試行を増やした再測定）

- 回答：サブエージェント（Sonnet と Opus）。指示は `tools/eval_subagent.md` の型で、回答は本人が `outputs/` に全文で書いた。
- official-names と no-copy はコードで採点（`../../graders/`、no-copy v3、official-names v2）。verify-capability-trace は腕を伏せた Opus 1 体が採点。
- verify-capability-trace の with は、削った規則を戻した本文で測った。

| ケース | with | without | 判定 |
| --- | --- | --- | --- |
| official-names | 3/3 | 2/3（0.1.0 の 1 回を含む） | 残す |
| no-copy | 3/3 | 1/3（0.1.0 の 1 回を含む） | 残す |
| verify-capability-trace | 2/2 | 2/2 | 規則は削ったまま |

採点を直した経緯は docs/decisions.md。
