# thinking

> **検証中（experimental）です。** 名前・構成・書式は、予告なく変わります。

考える作業を 4 つの skill に分け、対象ごとの基準を「観点」のファイルにした plugin です。常に一覧に載るのは 4 つの説明だけで、観点は、作業の途中で対象に合うものだけを読みます。

| skill | 受け取る物 | 渡す物 | しないこと |
| --- | --- | --- | --- |
| `structuring`（ほどく） | 依頼、事実、目的 | 要素と関係 | 分け方を決める |
| `shaping`（分ける） | 要素。無ければ対象そのもの | 単位、責務、契約の案 | 1 つの単位の中身を直す |
| `judging`（判断する） | 物や案が 1 つ以上 | 判定の案と、覆る条件 | 人の代わりに決める、コードの不具合探し |
| `proving`（証明する） | 主張、報告、変更 | 主張ごとの証拠と、未確認の点 | ふつうの調べもの、画面や状態の確認 |

`reviewer`（agent）は、書いていない人の目で、渡された成果物を、渡された基準に照らして確かめます。観点のファイルも、基準としてそのまま渡せます。

## つなぎ方

受け渡す物は 6 種類です: 問い、要素、案、根拠、判定、決定。**決定だけは、人が作ります。**

1. 前の工程を要求しない。足りない入力は、要る分だけ補い、推測と書く。
2. 次の工程を名指ししない。渡す物の種類だけを約束する。
3. 入力を書き換えない。
4. 外（Linear、PR、Slack）へ書かない。それは出し先ごとの skill の仕事。
5. 合う観点が無ければ、目的から基準を作り、そう書く。

## 観点を足す

`lenses/<名前>.md` を書き、`lenses/README.md` の表に 1 行足します。補足の資料は `lenses/<名前>/` に置きます。リポジトリだけで使う基準は、そのリポジトリの `.agents/lenses/` に同じ形で置きます。食い違うときは、リポジトリの観点が勝ちます。

足すのは、同じ失敗が 2 回出たものだけにします。

## 確かめ方

```
python3 -m unittest discover -s plugins/thinking/tests        # 観点への道が切れていないか（CI でも動く）
python3 tools/audit_graders.py plugins/thinking               # 採点そのものの検査
claude plugin eval plugins/thinking --runs 3 --model sonnet --no-publish --trust-plugin -j 8
```

結果は [evals/README.md](evals/README.md)、この形にした理由は [docs/decisions.md](docs/decisions.md) にあります。元の 9 個の plugin の説明と限界は `docs/origins/`、それらの過去の評価は `evals-history/` に残しています。
