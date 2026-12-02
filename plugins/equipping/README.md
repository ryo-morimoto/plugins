# equipping

> **検証中（experimental）です。** より良いスコープに組み替える可能性が高く、名前・構成・書式は、予告なく変わります。

Linear の文書を保存する直前に検査し、未決を残した文書や、文書の情報（状態、見直し日など）が散らばった文書の保存を止めます。

- **フック**（Claude Code）: Linear の `save_document` の直前に、未決（未定、TBD、要確認、下書き、空欄の「-」など）と、冒頭の1行以外にある文書の情報を検査します。止めるときは、項目ごとに取れる行動（決まっていれば値を書く、決まっていなければ文書から外して利用者に聞く）を示し、言い換えてすり抜けることと、原文にない決定や条件を作ることを禁じます。
- **検査** `scripts/check_doc.py`: フックが使う検査に加えて、手で回すと描画（HTML と PNG）、評価関数 J（[docs/evaluation.md](docs/evaluation.md)）、日本語の言い回し（`jplint.sh`）も1回で判定します。

## スキルを入れていない理由

2026-12-02 の eval（`evals/runs/`、サブエージェントで各1回）の結果です。

| 版 | 中身 | 結果 |
|---|---|---|
| 0.1.0 | スキル `placing` と `distilling`、原則と具体の規則 | 写しを作らない・仕組みを足さないの2ケースで、プラグインの有無による差がなかった |
| スキルとフックの比較 | 未決を含むメモから文書を作る2ケース | 失敗の名前だけを返すフックは、言い換えですり抜けられ、閉じる条件も作られた。取れる行動を示すフックは、2ケースとも未決を外して利用者に聞き、何も足さなかった。スキルより1回あたり約1.5万トークン少なく、毎ターンの読み込みもない |

台帳で J を測ることにしか効果がないと分かるまで、スキルは入れません。

## 入れる前に知っておくこと

- **フックは、ほかの skill や手作業の依頼による Linear の文書の保存にも効きます。** issue や project の保存には効きません。
- 目印は日本語です。英語の文書の未決（`TBD`、`TODO` 以外）は見逃します。
- 手で回す検査には `markdown-it-py`、`playwright`（Chromium）、`npm`、`git` が要ります。フックは Python 3 の標準ライブラリだけで動きます。
- claude.ai に `mapping-prose-to-structure` を上げている場合は、そちらを外してください。equipping はその後継で、元の skill の文面と、移したときの判断は [docs/predecessor/](docs/predecessor/README.md) にあります。

## インストール

```
/plugin install equipping --marketplace ryo-morimoto/plugins
```

## 確かめ方

無料（CI でも動きます）:

```
python3 -m unittest discover -s plugins/equipping/tests
```

振る舞い（モデルの利用量がかかります。plugin のディレクトリで実行）:

```
claude plugin eval . --runs 1 --model sonnet --no-publish --trust-plugin --max-cost-usd 1
```

## 分かっている限界

- eval はサブエージェントで各1回です。`claude plugin eval` ではまだ回していません（`evals/hypotheses.yaml`）。
- フックは評価の偽の Linear でだけ試しました。本物の Linear では試していません。
- 目印に合わない言い換え（「まだ決まっていません」など）は、機械では止められません。止めるときの文面で防いでいます。
