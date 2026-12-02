# plugins

> **検証中（experimental）です。** より良いスコープに組み替える可能性が高く、名前・構成・記録の書式は、予告なく変わります。

[Agent Plugins](https://agent-plugins.org/) の形に寄せた、agent plugin を置くリポジトリです。動作を確認しているのは、Claude Code だけです。

<!-- plugins:start -->
| plugin | 内容 |
| --- | --- |
| [pr-review](plugins/pr-review/README.md) | PR のレビューで、気づきの整理、優先づけの案、コメントの下書き、独立した確認までを助ける |
| [thought-experiments](plugins/thought-experiments/README.md) | 思考実験を一緒に回し、標準や論文の分類を軸にした地図で、空いているところと次の推論の方向を選べるようにする |
| [naming](plugins/naming/README.md) | Tellman の方法で名前を付ける・変える。範囲をまとめて直すときは、名前を数え上げ、指摘がなくなるまで繰り返し、判定を台帳に残す |
| [maintainer-judgment](plugins/maintainer-judgment/README.md) | 破壊的な変更（削除・名前の変更・非推奨）、外からの要望や PR への返答、既定値、標準の UI 部品か自作か、を判断するときの、複数の OSS で見られたパターン |
| [skill-tuning](plugins/skill-tuning/README.md) | skill の指示が振る舞いを変えているかを測り、効いていない指示を削る |
| [rust-perf-surgery](plugins/rust-perf-surgery/README.md) | Rust の性能改善を、システムの指標で測り、振る舞いが変わらないことを証明しながら進める |
| [issue-understanding](plugins/issue-understanding/README.md) | 課題やバグ報告を理解し評価する記録を下書きする。報告者の主張と確かめた証拠を分け、判断は人に任せる |
| [shaping-linear-work](plugins/shaping-linear-work/README.md) | 非推奨。work-design と use-linear に置き換えた。Linear の作業を組み立てて書き、名前と本文を検査してから保存する |
| [partitioning](plugins/partitioning/README.md) | モジュールの契約、業務のコンテキスト、組織の決定権を、それぞれ別の要素から考え始めて決め、各責務と各性質がちょうど一つの単位に属するかを共通の検査で確かめる |
| [work-design](plugins/work-design/README.md) | 作業の設計のうち、評価で効果を確かめた2つの責務（structuring：要素と関係を取り出す、shaping：責務と境界を設計する）。道具に依存しない |
| [use-linear](plugins/use-linear/README.md) | Linear でできることを今の一次情報で確かめてから、Linear の今の機能で作業を運ぶ |
| [equipping](plugins/equipping/README.md) | Linear の文書の保存の直前に、未決と散らばった文書の情報を検査して止め、決まっていない項目は外して利用者に聞くよう促す |
| [eval-kit](plugins/eval-kit/README.md) | LLM アプリやエージェントの評価を、使える資源に合わせた段階（lite / standard / rigorous）で作り、監査し、保ち、ハーネスの指示を削れるかを前後の対比較で決める |
| [comparing](plugins/comparing/README.md) | 両方に当てはまる観点のもとに並べて判定する比較をし、何を何と・どの観点で・何を基準に・どれだけの根拠で比べたかを明示する。比較になっていない依頼には、比較が成り立つ形を提案する |
| [sizing-upfront-design](plugins/sizing-upfront-design/README.md) | 設計・定義・調査・計画を、行動の前にどれだけやり、いつ止めるかを、その一歩が書き手の頭の外から証拠を返すかで決める |
<!-- plugins:end -->

plugin の使い方は、それぞれの README を見てください。

plugin を足すときは、`plugins/<name>/plugin.json`（Agent Plugins 1.0）と `.claude-plugin/marketplace.json` の 2 つだけを書き、`python3 tools/catalog.py render` で Claude Code の manifest とこの表を生成します。`check` は CI でも動きます。

ライセンス: MIT（`LICENSE`）
