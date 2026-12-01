# work-design

> **検証中（experimental）です。** 名前・構成・書式は、予告なく変わります。

作業の設計のうち、評価で効果を確かめた2つの責務の skill です。原点は Shape Up です。

| skill | 責務 | やらないこと |
| --- | --- | --- |
| `structuring` | 具体（依頼、手段、出来事）を観測できる要素に分け、目的に照らして要素と関係を取り出す | 責務を割り当てる |
| `shaping` | 要素と関係から、責務（1つの変更理由と守る規則）と境界を設計する | 環境（予算、人、時間、道具）を見る |

`fitting`（環境の中で今回の範囲を取捨する）と `betting`（賭ける・続ける・やめるを決める）は、skill なしでも同じ結果になったので外しました（[docs/decisions.md](docs/decisions.md)）。

Linear で作業を運ぶときは、別の plugin `use-linear` を使います。この plugin は Linear の言葉を持ちません。

## 評価にかかったコスト

回答1件あたりサブエージェント約 5 万トークン（Sonnet、Opus とも）。2026-12-02-r2 は回答 32 件、採点 2 件、監査 1 件、振り分け 3 件で、合計約 220 万トークン。

## 確かめ方

```
python3 -m unittest discover -s plugins/work-design/tests
```

評価は eval-kit の形式で `evals/` にあります。規則を足す前に読むのは [docs/decisions.md](docs/decisions.md) です。
