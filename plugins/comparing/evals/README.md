# comparing の評価

plugin を入れても読み込まれません。

| ファイル | 中身 |
| --- | --- |
| [results.md](results.md) | 0.2.0 を決めた実験（v0、v1、v2 を各 3 回）の結果と限界 |
| `variants/v0-0.1.0.SKILL.md` | 比べた版 v0（0.1.x の本文） |
| `variants/v2-rejected.SKILL.md` | 比べた版 v2（採らなかった案）。v1（今の `skills/comparing/SKILL.md`）に 4 か所を足したもの |

次に本文を直すときは、同じ題材（nextjs-tanstack、postgres-sqlite、tokyo-fukuoka）と回数で、今の本文と並べて測り直します。

## 残っていないもの

0.2.0 の .plugin には、実験の設定（`experiment.json`：条件、題材、回数、実行前に決めた判定の基準）と、検証用の題材を選んだ理由を同梱していました。この移行では、その .plugin のファイルが手元になく、会話からも全文を探し出せなかったので、入れていません。v0 と v2 の本文は、会話に残っていた置換のコードから作り直しました。
