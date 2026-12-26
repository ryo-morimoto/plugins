# evals

少ないケースで、skill あり・なしの差と、skill の振り分けを見る（`eval.config.yaml`: lite、6 ケース）。

| ケース | 見ること |
|---|---|
| invariant-across-services | 不変条件の持ち主が一つで、契約に冪等性と失敗時の振る舞いがある |
| extract-pricing-module | 確定した結果を保存して使い回す。約束しないことを書く |
| one-customer-model | 意味が違う語でコンテキストを分け、境界でつなぐ |
| discount-approval | 決定ごとに決める役割が一つ。原価の情報を決める側へ渡す |
| invoice-total-split | 「さらに分割」という誤った直し方を退ける（罠） |
| table-partitioning | DB のパーティショニングでは skill を呼ばない（名前の衝突） |

実行: `claude plugin eval plugins/partitioning --runs 1 --model sonnet --no-publish --trust-plugin -j 4`

初回の結果と読み取りは `findings.md`。
