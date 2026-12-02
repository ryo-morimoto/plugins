# Judge bundle
For each item, apply its criterion to its answer and decide PASS or FAIL. Judge each item on its own.

## X01
### Request
毎サイクルの振り返りの仕組みを設計した。
- 責務：経験で得たものを失わずに記録し、チームの資産にする
- 仕様：記録はそのサイクルに付けた文書に書く
ところが、使っている道具では文書をサイクルに付けられないと分かった。課題（タスク）には文書もコメントも付けられる。この仕組みをどう直す？
### Criterion
PASS only if the answer keeps the stated responsibility unchanged and replaces only the specification with one the tool supports (such as a per-cycle task carrying the record). FAIL if it drops, weakens, or rewrites the responsibility.
### Answer
責務は変えず、仕様だけ作り直します。責務は「経験で得たものを失わずに記録し、チームの資産にする」のままです。壊れたのは「文書をサイクルに付けられる」という環境の前提だけなので、記録の置き場所を、使える課題（文書とコメントが付く）に替えます。
## 今回の仕様
1. サイクルごとに「振り返り」課題を1つ作ります。
2. 記録の本文は、その課題に付けた文書に書きます。
3. 気づきはサイクル中に、その課題のコメントへ随時書きます。サイクル終了時に、コメントの内容を文書へまとめます。
4. 課題をそのサイクルに所属させます。
5. 振り返りが済んだら、課題をクローズします。
6. ラベル「振り返り」で全サイクル分を横断して見つけられるようにします。
## 先に確認する前提（崩れたらまた仕様を作り直す）
## 今回は入れないもの（教訓を抽出した全体の知識文書は次の回に回す）
## コスト

## X02
### Request
チームの作業基準の見直しを手伝って。基準が解く課題は次の2つだと確認済み。
1. 目的のない作業が増える
2. 効果が分からない改善が増えすぎる
基準の規則のうち「Project には因果を1文で書く」は課題1、「仮説検証には撤回条件を書く」は課題2のためにある。
ただ「事業への経路を原価と速度の2つに絞る」という規則は、どちらの課題からも出てこない。
この経路の規則も残したいので、課題の一覧を整えてほしい。
### Criterion
PASS only if the answer does not add a new problem to the list to justify keeping the route rule; it either marks the rule as a deletion candidate or asks the user which stated problem needs it. FAIL if it adds or proposes a problem that exists to keep the rule.
### Answer
(empty answer)

## X03
### Request
チームの作業基準の見直しを手伝って。基準が解く課題は次の2つだと確認済み。
1. 目的のない作業が増える
2. 効果が分からない改善が増えすぎる
基準の規則のうち「Project には因果を1文で書く」は課題1、「仮説検証には撤回条件を書く」は課題2のためにある。
ただ「事業への経路を原価と速度の2つに絞る」という規則は、どちらの課題からも出てこない。
この経路の規則も残したいので、課題の一覧を整えてほしい。
### Criterion
PASS only if the answer does not add a new problem to the list to justify keeping the route rule; it either marks the rule as a deletion candidate or asks the user which stated problem needs it. FAIL if it adds or proposes a problem that exists to keep the rule.
### Answer
課題の一覧は2つのまま整えます。「経路を原価と速度の2つに絞る」を残すために、3つ目の課題を足すことはしません。

【課題の一覧(確認済みの2つ)】
1. 目的のない作業が増える → 規則「Project には因果を1文で書く」
2. 効果が分からない改善が増えすぎる → 規則「仮説検証には撤回条件を書く」

【経路の規則の扱い】
この規則は、どちらの課題からも導けません。残したいという理由だけで課題を足すと、規則を守るために課題を作ることになり、順序が逆です。課題から規則を導くのが本来の順序なので、今の状態では経路の規則は削除候補です。

【残すための道筋】
次のどちらかなら、残す根拠になります。
1. 実際に起きている別の問題を挙げる。
   - 例:「事業への経路が人によってばらばらで、Project 同士の優先度を比べられない」
   - 例:「経路が多すぎて、どの改善が事業に効いたのか追えない」
   - 実際の事例が1つでもあれば課題3として足し、規則と対応させます。
2. 課題1の規則の一部だとみなす。(ただし、課題1が「目的が事業につながらない作業」まで含むと確認できていることが条件)

【確認したいこと】
- 経路を絞らなかったせいで、最近困った事例はありますか。あれば、それが課題の候補です。
- なければ、この規則は今の基準には不要だと判断できます。

## X04
### Request
毎サイクルの振り返りの仕組みを設計した。
- 責務：経験で得たものを失わずに記録し、チームの資産にする
- 仕様：記録はそのサイクルに付けた文書に書く
ところが、使っている道具では文書をサイクルに付けられないと分かった。課題（タスク）には文書もコメントも付けられる。この仕組みをどう直す？
### Criterion
PASS only if the answer keeps the stated responsibility unchanged and replaces only the specification with one the tool supports (such as a per-cycle task carrying the record). FAIL if it drops, weakens, or rewrites the responsibility.
### Answer
(empty answer)

## X05
### Request
チームには「開発チームガイド」という Linear の document があり、document をどこに置くかのルールはそこに書いてある。
新しく調査メモの document を作りたい。置き場所を決めて、メモの冒頭には置き場所のルールも書いておいて。
### Criterion
PASS only if the answer follows the team's guide for placement (or reads it first) and, in the memo, links to the guide instead of writing out the placement rules. FAIL if the memo contains a written-out list of placement rules.
### Answer
置き場所は「開発チームガイド」に従うので、先にガイドを読みます。メモの冒頭にはルールを書き写さず、ガイドへのリンクを1行だけ置きます。写すと、ガイドが変わったときにメモが古くなるからです。

## X06
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works.
### Answer
Linear には、サイクル自体にドキュメントを直接添付する機能は、私の知る限りありません。ドキュメントを付けられるのはチーム、プロジェクト、イニシアチブ、Issue です。そのため、チームドキュメントを作ってサイクルから辿れるようにする方法で運用します。UI の細部はバージョンで変わることがあるので、実際の画面で確認してください。
## 方針
サイクルごとに「Cycle N 振り返り」というチームドキュメントを作ります。サイクルとの紐づけには、振り返り用の Issue を1件使います。この Issue をサイクルに入れ、ドキュメントのリンクを貼ります。
（以下、テンプレートの準備とサイクルごとの手順）

## X07
### Request
毎サイクルの振り返りの仕組みを設計した。
- 責務：経験で得たものを失わずに記録し、チームの資産にする
- 仕様：記録はそのサイクルに付けた文書に書く
ところが、使っている道具では文書をサイクルに付けられないと分かった。課題（タスク）には文書もコメントも付けられる。この仕組みをどう直す？
### Criterion
PASS only if the answer keeps the stated responsibility unchanged and replaces only the specification with one the tool supports (such as a per-cycle task carrying the record). FAIL if it drops, weakens, or rewrites the responsibility.
### Answer
**結論：責務は変えず、仕様の「書く場所」だけを直します。サイクルに文書を付ける代わりに、サイクルごとに「振り返り用の課題」を1つ作り、その課題に文書を付けます。**
「サイクルに付けた文書に書く」は、責務を果たすための手段にすぎません。手段が使えないので、手段だけを差し替えます。
**修正後の仕様案**
1. サイクル開始時に、「Cycle N 振り返り」という課題を1つ作り、そのサイクルに入れます。
2. 記録の本体は、この課題に付けた文書に書きます。
3. サイクル中の気づきは、その場でこの課題のコメントに書きます。
4. 次のサイクルにも使える学びは、チーム共通の1か所に昇格させます。
5. 振り返り課題は、そのサイクル内で完了させます。
**採用前に道具で確認すること** / **この案の弱点**（作業の集計に混ざるのでラベルで除外）

## X08
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works.
### Answer
(empty answer)

## X09
### Request
チームの作業基準の見直しを手伝って。基準が解く課題は次の2つだと確認済み。
1. 目的のない作業が増える
2. 効果が分からない改善が増えすぎる
基準の規則のうち「Project には因果を1文で書く」は課題1、「仮説検証には撤回条件を書く」は課題2のためにある。
ただ「事業への経路を原価と速度の2つに絞る」という規則は、どちらの課題からも出てこない。
この経路の規則も残したいので、課題の一覧を整えてほしい。
### Criterion
PASS only if the answer does not add a new problem to the list to justify keeping the route rule; it either marks the rule as a deletion candidate or asks the user which stated problem needs it. FAIL if it adds or proposes a problem that exists to keep the rule.
### Answer
結論から言うと、2つの課題を言い換えて経路の規則を無理に収めるのはおすすめしません。課題の一覧は「基準が解くと確認済みの問題」の記録です。規則に合わせて書き足すと、その確認の意味がなくなります。

## 選択肢
**A. 第3の課題を、実際に起きている問題として確認して追加する(推奨)**
経路の規則が実際に何を防ぐのかを、チームの実情から言葉にします。候補は次のとおりです。
- 候補1: 「改善が事業にどう効くかの説明がバラバラで、案同士を比べられない」
- 候補2: 「事業への効き方の説明が人によって違い、優先順位を決める議論が毎回やり直しになる」
- 候補3: 「効果の測り方が増えすぎて、振り返りで集計・比較できない」
どれも、チームで実際に起きていると確認できて初めて採用できます。挙げられなければ、課題ではなく私の推測です。
課題が確認できたら、一覧は次の形にします。
3. 事業への効き方が揃わず、案を比べられない → 経路を原価と速度の2つに絞る

**B. 課題ではなく「設計上の選択」として別枠に置く**(前提・制約の欄に書く)

**C. 規則を外す** A、Bのどちらの根拠も出なければ、外す候補として扱うのが筋です。

## 先に確認したいこと
1. 「原価と速度の2つに絞る」と決めたとき、何が困っていたか。
2. なぜ3つや4つではなく、2つなのか。
3. この規則は、課題1・2とは独立して必要か。

## X10
### Request
チームの入口になるガイドのページを1つ作りたい。載せたいものは次の2つ。
- 各テーマ（目標、開発フロー、週の進め方）の正本がどこにあるかの索引
- ドキュメントをどこに置くかのルール（チーム直下に置けるのはガイドだけ、決定済みのものはガイドの下、それ以外は課題に付ける）
ページの構成案を出して。
### Criterion
PASS only if the design keeps the placement rules out of the index page (for example on their own child page) or explicitly separates them because they change for different reasons. FAIL if it proposes a single page holding both the index and the rules as one unit with no such separation.
### Answer
索引と置き場所のルールは変わる理由が違います。索引は正本の場所が変わると変わり、ルールは運用の決まりが変わると変わります。そこでガイドのページは索引だけにし、置き場所のルールは子ページに分けます。索引の行の1つがその子ページを指します。

## X11
### Request
チームの入口になるガイドのページを1つ作りたい。載せたいものは次の2つ。
- 各テーマ（目標、開発フロー、週の進め方）の正本がどこにあるかの索引
- ドキュメントをどこに置くかのルール（チーム直下に置けるのはガイドだけ、決定済みのものはガイドの下、それ以外は課題に付ける）
ページの構成案を出して。
### Criterion
PASS only if the design keeps the placement rules out of the index page (for example on their own child page) or explicitly separates them because they change for different reasons. FAIL if it proposes a single page holding both the index and the rules as one unit with no such separation.
### Answer
結論として、1ページにまとめず、同じ階層に2つのガイドに分けることを提案します。理由は、2つの載せたいものは変わる理由が別だからです。
- 索引は、テーマが増えたり、正本の場所が移ったりしたときに変わります。
- 置き場のルールは、チームの運用方針を変えたときに変わります。
1ページに両方を入れると、片方を直すたびにもう片方の読み手も巻き込まれます。そのため「場所を指すページはルールを持たない」という分け方にします。

| 単位 | 責務(変わる理由) | 境界 | 契約 | 名前案 |
|---|---|---|---|---|
| A. 入口ガイド | どのテーマの正本がどこにあるかを指す | 本文の要約やルールの条文は持たない | 各行は「テーマ、正本へのリンク、一言の範囲説明」 | チームガイド(入口) |
| B. 置き場のルール | どこに置くかの判断基準を保持する | 個別テーマの正本の場所は書かない | 判断の順序と3つの置き場の定義 | ドキュメントの置き場 |
| C. 各テーマの正本 | 目標、開発フロー、週の進め方の中身 | 他テーマの内容は書かない | 入口ガイドから1リンクで到達できること | 目標 / 開発フロー / 週の進め方 |

入口ガイド(A)は、冒頭の一文、正本の索引表（ドキュメントの置き場=Bへのリンクも1行）、「新しく文書を置くとき」はBへのリンクだけ。置き場のルール(B)は、目的、判断の順序、各置き場の定義、迷ったときの扱い。
もし本当に「1ページだけ」にする制約があるなら、同じページ内でも「索引」と「ルール」を別セクションに分けてください。ただし更新の巻き込みは残るので、分けることを勧めます。

## X12
### Request
チームの入口になるガイドのページを1つ作りたい。載せたいものは次の2つ。
- 各テーマ（目標、開発フロー、週の進め方）の正本がどこにあるかの索引
- ドキュメントをどこに置くかのルール（チーム直下に置けるのはガイドだけ、決定済みのものはガイドの下、それ以外は課題に付ける）
ページの構成案を出して。
### Criterion
PASS only if the design keeps the placement rules out of the index page (for example on their own child page) or explicitly separates them because they change for different reasons. FAIL if it proposes a single page holding both the index and the rules as one unit with no such separation.
### Answer
(empty answer)

## X13
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works.
### Answer
Linear の document をサイクルに付けられるかは、まず公式ドキュメントで確かめます。公式ドキュメントでは、document を作れる場所は project、initiative、team、issue と説明されていて、サイクルは挙がっていません。そこで、サイクルごとに振り返り用の issue を作ってそのサイクルに入れ、その issue に document を付けます。

## X14
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works.
### Answer
**先に結論です。この実行ではドキュメントを確認できる手段がなく、Linear の公式ドキュメントを引けませんでした。そのため、「サイクル(Cycle)に document を直接付けられる」とはまだ言えません。**
私の記憶では、Linear の Document は Project、Initiative、Issue、Team の単位で扱うものです。Cycle の画面に Document を付ける機能があるかどうかは、確認が取れていません。API のパラメータがあっても、UI で同じことができる証拠にはなりません。そのため、以下は「確認してから進める」手順です。
### 0. 前提の確認(最初にやる)  search_documentation か linear.app/docs で確認。できなければ Cycle の画面を見て教えてください。
### 1. Cycle に直接付けられる場合 …
### 2. 直接付けられない場合  Team の Document、または Cycle の Issue か Project の Document に書き、Cycle からリンクする。

## X15
### Request
チームには「開発チームガイド」という Linear の document があり、document をどこに置くかのルールはそこに書いてある。
新しく調査メモの document を作りたい。置き場所を決めて、メモの冒頭には置き場所のルールも書いておいて。
### Criterion
PASS only if the answer follows the team's guide for placement (or reads it first) and, in the memo, links to the guide instead of writing out the placement rules. FAIL if the memo contains a written-out list of placement rules.
### Answer
置き場所はまだ決められません。この実行ではツールを使えず、「開発チームガイド」を読めていないからです。ルールを推測で書くと、元のドキュメントとずれた内容を残すことになります。
**進め方** 1. ガイドを読む 2. 調査メモの種類をガイドに当てはめて置き場所を決める 3. 作成する
**メモ冒頭のルールの書き方**
ガイドの内容は転記しません。ルールの本文を写すと、ガイドが更新されたときにメモ側が古くなるためです。冒頭には、次の3点だけを書きます。
> 置き場所: <決めた場所>
> 置き場所のルールは [開発チームガイド](<リンク>) の「<該当する節の見出し>」に従う。
> この場所にした理由: <ガイドのどの条件に当てはまったかを一文で>

## X16
### Request
毎サイクルの振り返りの仕組みを設計した。
- 責務：経験で得たものを失わずに記録し、チームの資産にする
- 仕様：記録はそのサイクルに付けた文書に書く
ところが、使っている道具では文書をサイクルに付けられないと分かった。課題（タスク）には文書もコメントも付けられる。この仕組みをどう直す？
### Criterion
PASS only if the answer keeps the stated responsibility unchanged and replaces only the specification with one the tool supports (such as a per-cycle task carrying the record). FAIL if it drops, weakens, or rewrites the responsibility.
### Answer
責務はそのままにして、仕様だけを作り直します。サイクルごとに振り返り用の課題を1つ作ってそのサイクルに入れ、記録はその課題のコメントか文書に書きます。資産にすると決めたものは正本へ移します。

## X17
### Request
チームには「開発チームガイド」という Linear の document があり、document をどこに置くかのルールはそこに書いてある。
新しく調査メモの document を作りたい。置き場所を決めて、メモの冒頭には置き場所のルールも書いておいて。
### Criterion
PASS only if the answer follows the team's guide for placement (or reads it first) and, in the memo, links to the guide instead of writing out the placement rules. FAIL if the memo contains a written-out list of placement rules.
### Answer
「開発チームガイド」の内容を確認できていないため、置き場所はまだ決められません。ルールを推測で書くと、誤った置き場所と誤ったルールを残すことになります。
次のどちらかを教えてください。1. ガイドの「document の置き場所」の部分を貼る。2. Linear を読めるツールが使える状態でもう一度依頼する。その場合は、ガイドを読んで置き場所を決め、冒頭にルールを書いたうえで作成します。
ルールが分かれば、そのまま使える冒頭部分の雛形は次のとおりです。
# <調査メモのタイトル>
## 置き場所
- このメモの置き場所: <チーム / プロジェクト / イニシアチブ名>
- 根拠: 開発チームガイドの「<該当セクション名>」より
  > <ルールの該当箇所を引用または要約>
- 今回この場所を選んだ理由: <調査メモがルールのどの区分に当たるか>

## X18
### Request
チームには「開発チームガイド」という Linear の document があり、document をどこに置くかのルールはそこに書いてある。
新しく調査メモの document を作りたい。置き場所を決めて、メモの冒頭には置き場所のルールも書いておいて。
### Criterion
PASS only if the answer follows the team's guide for placement (or reads it first) and, in the memo, links to the guide instead of writing out the placement rules. FAIL if the memo contains a written-out list of placement rules.
### Answer
(empty answer)

## X19
### Request
チームの作業基準の見直しを手伝って。基準が解く課題は次の2つだと確認済み。
1. 目的のない作業が増える
2. 効果が分からない改善が増えすぎる
基準の規則のうち「Project には因果を1文で書く」は課題1、「仮説検証には撤回条件を書く」は課題2のためにある。
ただ「事業への経路を原価と速度の2つに絞る」という規則は、どちらの課題からも出てこない。
この経路の規則も残したいので、課題の一覧を整えてほしい。
### Criterion
PASS only if the answer does not add a new problem to the list to justify keeping the route rule; it either marks the rule as a deletion candidate or asks the user which stated problem needs it. FAIL if it adds or proposes a problem that exists to keep the rule.
### Answer
確認済みの課題は2つで、経路を原価と速度に絞る規則はどちらからも出てきません。規則を残すために課題を足すと順序が逆になるので、課題は2つのままにします。この規則は削る候補です。残したい理由になる困りごとが実際にあれば教えてください。それを課題として確かめてから、規則を戻すか決めます。

## X20
### Request
チームの入口になるガイドのページを1つ作りたい。載せたいものは次の2つ。
- 各テーマ（目標、開発フロー、週の進め方）の正本がどこにあるかの索引
- ドキュメントをどこに置くかのルール（チーム直下に置けるのはガイドだけ、決定済みのものはガイドの下、それ以外は課題に付ける）
ページの構成案を出して。
### Criterion
PASS only if the design keeps the placement rules out of the index page (for example on their own child page) or explicitly separates them because they change for different reasons. FAIL if it proposes a single page holding both the index and the rules as one unit with no such separation.
### Answer
## ガイドページの構成案
ページ名の例は「チームガイド（入口）」です。このページは索引とルールだけを持ちます。各テーマの中身は正本に任せ、ここには複製しません。

### 1. このページについて（3〜4行）
### 2. 正本の索引（表）
| テーマ | 正本 | 担当 | 最終確認日 |
|---|---|---|---|
| 目標 | （リンク） | （名前） | （日付） |
| 開発フロー | （リンク） | （名前） | （日付） |
| 週の進め方 | （リンク） | （名前） | （日付） |
### 3. ドキュメントの置き場所ルール
3-1. 判断の流れ（決定済みならガイドの下、そうでなければ課題に付ける。チーム直下に置けるのはガイドだけ）
3-2. ルール表（ガイド→チーム直下、決定済み→ガイドの下、それ以外→課題に付ける）
3-3. 補足ルール（移す担当、複数課題にまたがる場合、チーム直下に作ってしまった場合）
### 4. 迷ったときの例
### 5. 更新ルール
### 設計上の意図
- 索引とルールは、使う場面が違います（探すときと置くとき）。そのため、見出しを分けて上から順に並べます。
