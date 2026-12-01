# 2026-12-02 r2（試行を増やした再測定）

- 回答：サブエージェント（Sonnet と Opus）。指示は `tools/eval_subagent.md` の型で、回答は本人が `outputs/` に全文で書いた（要約していない）。
- with は skill の本文を指示に入れた腕、without は入れない腕。without の t1 は 0.1.0 の回を使った。
- 採点：`judge-bundle.md`（腕を伏せ、参照解と空の回答を混ぜた）を Opus 1 体が採点した。対応表は `judge-key.json`、判定は `judge-verdicts.json`。
- 集計：`python3 tools/eval_subagent.py tally`。判定の基準は測る前に決めた（docs/decisions.md）。

| ケース | with | without | 判定 |
| --- | --- | --- | --- |
| structuring-rules-from-problems | 3/3 | 1/3 | 残す |
| shaping-mixed-responsibility | 3/3 | 1/3 | 残す |
| betting-textbook-intervention | 2/2 | 2/2 | skill を外す |
| fitting-textbook-ledger | 2/2 | 2/2 | skill を外す |

振り分け（routing-independent）：依頼は作者でないサブエージェントが書いた（`../../cases/routing-independent.input.yaml`）。結果は `routing-independent-results.json`。Opus 18/18、Sonnet 15/18。

採点基準の独立監査：`grader-audit.md`。
