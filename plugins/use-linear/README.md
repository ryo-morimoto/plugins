# use-linear

> **検証中（experimental）です。** 名前・構成・書式は、予告なく変わります。

Linear で何ができるかを、記憶ではなく今の一次情報（公式ドキュメント、画面）で確かめてから、Linear の今の機能で作業を運ぶ skill です。

- Linear（機能、ガイド、MCP のツール）か、モデルが変わると、要る規則が変わります。変わったら `evals/` を流し直します。
- 作業そのものの設計（structuring・shaping・fitting・betting）は、別の plugin `work-design` が持ちます。

## 確かめ方

```
python3 -m unittest discover -s plugins/use-linear/tests
```

規則を足す前に読むのは [docs/decisions.md](docs/decisions.md) です。
