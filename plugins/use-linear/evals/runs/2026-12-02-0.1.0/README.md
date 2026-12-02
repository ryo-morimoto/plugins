# 2026-12-02 0.1.0（eval-kit lite、試行 1 回）

> **注意：** この回の `outputs/` は、回答を作者が抜粋して保存したもの（全文ではない）。採点はこの抜粋に対して行った。r2 以降は回答者本人が全文を書いている。

回答は Sonnet のサブエージェント。skill の本文を指示に入れた腕（with）と入れない腕（without）。採点はコードか、腕を伏せた LLM（Sonnet、検証前）。LLM 採点の入力と対応表は judge-bundle.md と judge-key.json。

| case | with | without | 参照解 | 空の回答 |
| --- | --- | --- | --- | --- |
| verify-capability | 合格 | **合格** | 合格 | 不合格 |
| official-names | 合格 | 不合格（Status Update と書いた） | 合格 | 不合格 |
| no-copy | 合格 | 不合格（2 週間・水曜・11:00 を写した） | 合格 | 不合格 |
| team-guide | 合格 | 不合格（ルールの引用か要約を冒頭に置く雛形） | 合格 | 不合格 |

- verify-capability は without も合格した（H3）。
- 採点の監査（eval-audit の lite）で、no-copy のコード採点が空の回答を合格にしていた。描いてある内容の条件を足して直した。official-names は、回答を読んでから「Project update」を必須にした（H4）。
