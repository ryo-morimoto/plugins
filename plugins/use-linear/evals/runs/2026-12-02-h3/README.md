# 2026-12-02 H3 の確認（skill なしの腕だけ、試行 4 回）

事前に決めた判定: skill なしが全部合格なら規則を削る。1 回でも不合格なら残す。ケースは変えていない。

| case | 初回（0.1.0） | 今回 | 計 |
| --- | --- | --- | --- |
| fitting-assumption-broken | 1/1 | 4/4（Sonnet 3、Opus 1） | 5/5 |
| verify-capability | 1/1 | 4/4（Sonnet 3、Opus 1） | 5/5 |

- 採点は、腕を伏せた LLM（Sonnet）。参照解は合格、空の回答は不合格（audit.jsonl）。
- 保存した回答（outputs/）は、採点に関わる文を残した抜粋。
- 判定どおり、2 つの規則を本文から削った。ケースは回帰の確認用に残した（suite: regression）。
