# shaping-linear-work

> **非推奨です。** [work-design](../work-design)（structuring、shaping）と [use-linear](../use-linear) に置き換えました。0.7.0 で Linear への保存前のフックを外したので、ほかの skill の保存は止めません。入れている場合は外してください。

> **検証中（experimental）です。** より良いスコープに組み替える可能性が高く、名前・構成・書式は、予告なく変わります。

Linear の作業（initiative、project、milestone、issue）を組み立てて書き、書き込む前に検査します。

- **Skill** `shaping-linear-work`: 実行時に読み込むのは `SKILL.md` 1 ファイル（2,000 字以内）。目的と制約を書き、手順は書きません。形の細部は、検査スクリプトの使い方と失敗文が持ちます。
- **検査** `skills/shaping-linear-work/scripts/lint_linear.py <dir>`: 名前、project の企画書、initiative、issue の本文、参照、ブロック関係。引数なしで、置き場所の一覧を表示します。Python 3 の標準ライブラリだけです。
- **フック**（Claude Code）: Linear への保存の直前に、名前、issue の本文の見出し、参照を検査し、不合格なら保存を止めます。

## 入れる前に知っておくこと

- **見出しは日本語です。** 本文のある issue の保存は、`完了時の状態`、`依頼者が決めること`、`完了の確かめ方` の見出しがないと止まります。英語の見出しには対応していません。
- **フックは、ほかの skill や手作業の依頼による Linear への保存にも効きます。**
- claude.ai に同じ名前の skill を上げている場合は、そちらを外してください。同じ名前の skill が 2 つ並びます。

## インストール

```
/plugin install shaping-linear-work --marketplace ryo-morimoto/plugins
```

## ワークスペースに合わせる

社内の資料の場所と、出典を必須にする基準の名前は、設定ファイルで足します。実行する場所からホームディレクトリまでの `.shaping-linear-work.json`、または環境変数 `SHAPING_LINEAR_CONFIG` が指すファイルを読みます。

```json
{
  "internal_hosts": ["wiki.example.com"],
  "standards": ["ISO 9001"]
}
```

| キー | 効果 | 既定 |
| --- | --- | --- |
| `internal_hosts` | このホストとその下位ドメインの URL には、場所と読んだ範囲を求めない | `linear.app`、`slack.com` |
| `standards` | 本文にこの名前があるのに外部 URL がなければ不合格 | `TOGAF`、`ISO 30401`、`DORA` |

## 確かめ方

無料（CI でも動きます）:

```
python3 -m unittest discover -s plugins/shaping-linear-work/tests
```

振る舞い（モデルの利用量がかかります。plugin のディレクトリで実行し、約 $0.5）:

```
python3 evals/screen.py
```

直し方と、評価の費用を抑える手順は [docs/maintaining.md](docs/maintaining.md)、この形にした理由と測定は [docs/decisions.md](docs/decisions.md) です。

## 分かっている限界

- 機械の検査は形だけを見ます。内容が正しいかは見ません。
- 評価の回答は 1 つのモデルでだけ測りました。回答側はコードを実行できないので、スクリプトに任せた規則は評価していません。
- フックは評価の偽の Linear でだけ試しました。本物の Linear では試していません。
- project と initiative の見出しは、フックでは検査しません。
- 英語の workspace の見出しに対応していません。
