# work-design

> **検証中（experimental）です。** 名前・構成・書式は、予告なく変わります。

作業の設計を、道具に依存しない4つの責務に分けた skill の集まりです。原点は Shape Up です。

| skill | 責務 | やらないこと |
| --- | --- | --- |
| `structuring` | 具体（依頼、手段、出来事）を観測できる要素に分け、目的に照らして要素と関係を取り出す | 責務を割り当てる |
| `shaping` | 要素と関係から、責務（1つの変更理由と守る規則）と境界を設計する | 環境（予算、人、時間、道具）を見る |
| `fitting` | 責務を物差しに、環境の中で今回つくる範囲と順序を取捨する | 責務を変える。価値で判断する |
| `betting` | 効くという仮説とコストを比べ、賭ける・続ける・やめるを決める | 形や範囲を決める |

Linear で作業を運ぶときは、別の plugin `use-linear` を使います。この plugin は Linear の言葉を持ちません。

## 確かめ方

```
python3 -m unittest discover -s plugins/work-design/tests
```

評価は eval-kit の形式で `evals/` にあります。規則を足す前に読むのは [docs/decisions.md](docs/decisions.md) です。
