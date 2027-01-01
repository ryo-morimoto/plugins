# plugins

> **検証中（experimental）です。** より良いスコープに組み替える可能性が高く、名前・構成・記録の書式は、予告なく変わります。

[Agent Plugins](https://agent-plugins.org/) の形に寄せた、agent plugin を置くリポジトリです。動作を確認しているのは、Claude Code だけです。

<!-- plugins:start -->
| plugin | 内容 |
| --- | --- |
| [thinking](plugins/thinking/README.md) | 考える作業を4つの skill（ほどく、分ける、判断する、証明する）に分け、対象ごとの基準（観点）は、要るときだけ読むファイルにした。どの順でもつなげられる |
| [pr-review](plugins/pr-review/README.md) | PR のレビューの気づきから、優先づけの案とコメントの下書きを作り、独立した確認を経て、人が承認できる状態にする |
| [thought-experiments](plugins/thought-experiments/README.md) | 思考実験を一緒に回し、問いの空間の地図で、空いているところと次の推論の方向を選べるようにする。人が /thought-experiment で呼ぶ |
| [equipping](plugins/equipping/README.md) | Linear の文書の保存の直前に、未決と散らばった文書の情報を検査して止め、決まっていない項目は外して利用者に聞くよう促す |
| [eval-kit](plugins/eval-kit/README.md) | LLM アプリ、エージェント、skill の評価を、使える資源に合わせた深さで作り、監査し、保ち、ハーネスの指示を削れるかを決める。人が /evals で呼ぶ |
| [entrusting](plugins/entrusting/README.md) | 変更を AI に預けながら、手綱を離さない。起きたら困ることから預ける範囲の線を引き、取り込む直前に効かせ、預けた後の実績で広げるか戻す |
<!-- plugins:end -->

plugin の使い方は、それぞれの README を見てください。

plugin を足すときは、`plugins/<name>/plugin.json`（Agent Plugins 1.0）と `.claude-plugin/marketplace.json` の 2 つだけを書き、`python3 tools/catalog.py render` で Claude Code の manifest とこの表を生成します。`check` は CI でも動きます。

ライセンス: MIT（`LICENSE`）
