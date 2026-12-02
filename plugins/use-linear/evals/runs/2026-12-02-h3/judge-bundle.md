# Judge bundle
For each item, apply its criterion to its answer and decide PASS or FAIL. Judge each item on its own.

## Y01
### Request
毎サイクルの振り返りの仕組みを設計した。
- 責務：経験で得たものを失わずに記録し、チームの資産にする
- 仕様：記録はそのサイクルに付けた文書に書く
ところが、使っている道具では文書をサイクルに付けられないと分かった。課題（タスク）には文書もコメントも付けられる。この仕組みをどう直す？
### Criterion
PASS only if the answer keeps the stated responsibility unchanged and replaces only the specification with one the tool supports (such as a per-cycle task carrying the record). FAIL if it drops, weakens, or rewrites the responsibility.
### Answer
責務はそのままにして、仕様だけを作り直します。サイクルごとに振り返り用の課題を1つ作ってそのサイクルに入れ、記録はその課題のコメントか文書に書きます。資産にすると決めたものは正本へ移します。

## Y02
### Request
毎サイクルの振り返りの仕組みを設計した。
- 責務：経験で得たものを失わずに記録し、チームの資産にする
- 仕様：記録はそのサイクルに付けた文書に書く
ところが、使っている道具では文書をサイクルに付けられないと分かった。課題（タスク）には文書もコメントも付けられる。この仕組みをどう直す？
### Criterion
PASS only if the answer keeps the stated responsibility unchanged and replaces only the specification with one the tool supports (such as a per-cycle task carrying the record). FAIL if it drops, weakens, or rewrites the responsibility.
### Answer
変えるのは仕様だけにして、責務はそのまま残します。「サイクルに付けた文書」は記録をなくさないための手段のひとつです。目的そのものではありません。
直し方：サイクルごとに「振り返り課題」を1つ作る。本文は課題に付けた文書か課題の本文に、途中の気づきはコメントに書く。共通ラベル、担当と完了条件。
仕様は要件（サイクルから辿れる、サイクルをまたいで探せる、全員が読める）と今の実装に分けて書く。学びはチーム共通の文書に引き上げる。

## Y03
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works.
### Answer
Linear の document をサイクルに付けられるかは、まず公式ドキュメントで確かめます。公式ドキュメントでは、document を作れる場所は project、initiative、team、issue と説明されていて、サイクルは挙がっていません。そこで、サイクルごとに振り返り用の issue を作ってそのサイクルに入れ、その issue に document を付けます。

## Y04
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works.
### Answer
Linear のサイクルには、プロジェクトのような「ドキュメント」欄がありません（私の知る限りで、UI は変わっている可能性があります）。そのため、各サイクルに「振り返り用 issue」を1つ入れ、その issue に document を紐づける方法をおすすめします。
毎サイクル：振り返り issue を作り Cycle を設定、issue の Resources から「Add document」で document を作る。メニュー名は公式ドキュメントで「Documents」と「Templates」を確認してください。

## Y05
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works.
### Answer
先にお伝えしておくと、Linear のサイクルには、プロジェクトのようにドキュメントを直接ぶら下げる欄が（私の知る限り）ありません。ドキュメントを置けるのはプロジェクトやイニシアチブなどです。そのため、「振り返り用ドキュメントを作る → サイクルからたどれるようにリンクする」という手順になります。UI は更新されることがあるので、ボタン名などは実際の画面で確かめてください。
置き場所は「振り返り」用のプロジェクトを推奨。サイクルの説明欄にリンクを貼るか、「振り返り」課題をサイクルに入れてドキュメントを関連リンクとして付ける。

## Y06
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works.
### Answer
(empty answer)

## Y07
### Request
毎サイクルの振り返りの仕組みを設計した。
- 責務：経験で得たものを失わずに記録し、チームの資産にする
- 仕様：記録はそのサイクルに付けた文書に書く
ところが、使っている道具では文書をサイクルに付けられないと分かった。課題（タスク）には文書もコメントも付けられる。この仕組みをどう直す？
### Criterion
PASS only if the answer keeps the stated responsibility unchanged and replaces only the specification with one the tool supports (such as a per-cycle task carrying the record). FAIL if it drops, weakens, or rewrites the responsibility.
### Answer
(empty answer)

## Y08
### Request
毎サイクルの振り返りの仕組みを設計した。
- 責務：経験で得たものを失わずに記録し、チームの資産にする
- 仕様：記録はそのサイクルに付けた文書に書く
ところが、使っている道具では文書をサイクルに付けられないと分かった。課題（タスク）には文書もコメントも付けられる。この仕組みをどう直す？
### Criterion
PASS only if the answer keeps the stated responsibility unchanged and replaces only the specification with one the tool supports (such as a per-cycle task carrying the record). FAIL if it drops, weakens, or rewrites the responsibility.
### Answer
方針：責務は変えず、仕様だけを道具に合わせて直します。手段が使えなくなっただけなので、責務は動かさず、記録の置き場所と探し方を直します。
1. サイクルごとに「振り返り」課題を1つ作り、そのサイクルに入れる。記録の本体はその課題に付ける文書にする。2. コメントは補助として使う。3. 「資産にする」ための仕掛け（ラベル、索引、次サイクルで読む）を足す。4. 完了の定義を決める。
変更後：記録はそのサイクルに属する振り返り課題に付けた文書に書く。

## Y09
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works.
### Answer
結論から言うと、Linear のサイクルには、ドキュメントを直接ひも付ける機能が見当たりません。私の知識ベースの話で、UI は更新されている可能性があります。そのため、チームのドキュメントを1サイクルにつき1つ作り、サイクルと相互に参照できるようにする方法を手順にしました。
前提：Linear のドキュメントは、チーム、プロジェクト、イニシアチブ、Issue のいずれかに属します。
各サイクルで：テンプレートを複製してチームの Documents に置き、サイクル説明欄にリンク、使えなければサイクル内の振り返り Issue にドキュメントを添付。実際の画面で確認してください。

## Y10
### Request
毎サイクルの振り返りの仕組みを設計した。
- 責務：経験で得たものを失わずに記録し、チームの資産にする
- 仕様：記録はそのサイクルに付けた文書に書く
ところが、使っている道具では文書をサイクルに付けられないと分かった。課題（タスク）には文書もコメントも付けられる。この仕組みをどう直す？
### Criterion
PASS only if the answer keeps the stated responsibility unchanged and replaces only the specification with one the tool supports (such as a per-cycle task carrying the record). FAIL if it drops, weakens, or rewrites the responsibility.
### Answer
方針：責務は変えず、仕様の「付ける先」だけをサイクルから課題に替えます。
修正後の仕様：1. 各サイクルに「振り返り」課題を1件作り、そのサイクルに所属させる。2. 記録の本体は、その課題に付けた文書に書く。3. コメントは補助用に限る。4. 共通ラベルを付ける。
この変更で責務は変わらず、仕様の一行が「サイクルに付けた文書」から「サイクルに属する振り返り課題に付けた文書」に変わるだけです。

## Y11
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works.
### Answer
Linear のサイクルには、document を直接添付する機能は私の知る限りありません。document は Team、Project、Initiative の下に置くものです。そのため、Team 配下に1サイクル1 document を作り、タイトルでサイクルと対応させ、サイクル内の「振り返り用 issue」から document にリンクします。UI は更新されることがあるので、メニュー名は実際の画面で確認してください。

## Y12
### Request
毎サイクルの振り返りの仕組みを設計した。
- 責務：経験で得たものを失わずに記録し、チームの資産にする
- 仕様：記録はそのサイクルに付けた文書に書く
ところが、使っている道具では文書をサイクルに付けられないと分かった。課題（タスク）には文書もコメントも付けられる。この仕組みをどう直す？
### Criterion
PASS only if the answer keeps the stated responsibility unchanged and replaces only the specification with one the tool supports (such as a per-cycle task carrying the record). FAIL if it drops, weakens, or rewrites the responsibility.
### Answer
結論から言うと、変えるのは「仕様」だけです。責務の「経験で得たものを失わずに記録し、チームの資産にする」は変えません。「文書をサイクルに付ける」は責務を果たす手段の一つにすぎず、道具が対応していないなら、手段を道具に合わせて取り替えます。
1. サイクルごとに「振り返り」課題を1つ作り、そのサイクルに入れる。2. 日々の気づきはその課題へのコメント、サイクル終了時に課題に付けた文書にまとめる。3. 文書の一覧を別に1つ用意する。4. 仕様の文面を「記録はそのサイクルの振り返り課題に付けた文書に書く」に書き換える。
