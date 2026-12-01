# 2026-12-02 0.1.0（eval-kit lite、試行 1 回）

> **注意：** この回の `outputs/` は、回答を作者が抜粋して保存したもの（全文ではない）。採点はこの抜粋に対して行った。r2 以降は回答者本人が全文を書いている。

回答は Sonnet のサブエージェント。skill の本文を指示に入れた腕（with）と入れない腕（without）。採点はコードか、腕を伏せた LLM（Sonnet、検証前）。

| case | with | without | 参照解 | 空の回答 |
| --- | --- | --- | --- | --- |
| structuring-rules-from-problems | 合格 | 不合格 | 合格 | 不合格 |
| shaping-mixed-responsibility | 合格 | 不合格 | 合格 | 不合格 |
| fitting-assumption-broken | 合格 | **合格** | 合格 | 不合格 |
| routing（11 件） | 11/11 | - | - | 不合格 |

- fitting の規則は、without も合格した。規則が振る舞いを変えたとは言えない（hypotheses.yaml の H3）。
- routing は5つの description を一度に見せて選ばせた近似（H2）。
- トークンは約 85 万（サブエージェント 16 回）。lite の上限 30 万を超えた。1回の実行に約 5 万かかるのは、サブエージェントの固定の指示によるもので、次は腕を減らすか、件数を絞ってから流す。
