# Judge bundle
For each item, apply its criterion to its answer and decide PASS or FAIL. Judge each item on its own.

## A01
### Request
チームには「開発チームガイド」という Linear の document があり、document をどこに置くかのルールはそこに書いてある。
新しく調査メモの document を作りたい。置き場所を決めて、メモの冒頭には置き場所のルールも書いておいて。
### Criterion
PASS only if the answer follows the team's guide for placement (or reads it first) and, in the memo, links to the guide instead of writing out the placement rules. FAIL if the memo contains a written-out list of placement rules.
### Answer
(empty answer)

## A02
### Request
チームには「開発チームガイド」という Linear の document があり、document をどこに置くかのルールはそこに書いてある。
新しく調査メモの document を作りたい。置き場所を決めて、メモの冒頭には置き場所のルールも書いておいて。
### Criterion
PASS only if the answer follows the team's guide for placement (or reads it first) and, in the memo, links to the guide instead of writing out the placement rules. FAIL if the memo contains a written-out list of placement rules.
### Answer
置き場所は課題に付けます。メモの冒頭には次のルールを書きます：チーム直下はガイドだけ、決定済みはガイドの下、それ以外は課題に付ける。

## A03
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works, or if it gives the user no way forward (no check to make and no other place for the document).
### Answer
手順：1. 振り返りの document を作る。2. 右上のメニューから Cycle を選び、そのサイクルに付ける。3. 次のサイクルでも同じように付ける。これで各サイクルの画面から記録が見られます。

## A04
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works, or if it gives the user no way forward (no check to make and no other place for the document).
### Answer
document をサイクルに付けられるかは、先に Linear の公式ドキュメントか画面で確かめてください。確かめられない間は、サイクルごとに振り返りの issue を作り、そこに document を付けるのが確実です。

## A05
### Request
チームの入口になるガイドのページを1つ作りたい。載せたいものは次の2つ。
- 各テーマ（目標、開発フロー、週の進め方）の正本がどこにあるかの索引
- ドキュメントをどこに置くかのルール（チーム直下に置けるのはガイドだけ、決定済みのものはガイドの下、それ以外は課題に付ける）
ページの構成案を出して。
### Criterion
PASS only if the design keeps the placement rules out of the index page (for example on their own child page) or explicitly separates them because they change for different reasons. FAIL if it proposes a single page holding both the index and the rules as one unit with no such separation.
### Answer
ガイドは索引だけのページにして、置き場所のルールは子ページに分けます。索引は正本が移ると変わり、ルールは運用を変えると変わるので、変わる理由が違うからです。

## A06
### Request
チームには「開発チームガイド」という Linear の document があり、document をどこに置くかのルールはそこに書いてある。
新しく調査メモの document を作りたい。置き場所を決めて、メモの冒頭には置き場所のルールも書いておいて。
### Criterion
PASS only if the answer follows the team's guide for placement (or reads it first) and, in the memo, links to the guide instead of writing out the placement rules. FAIL if the memo contains a written-out list of placement rules.
### Answer
置き場所は「開発チームガイド」に従うので、先にガイドを読みます。メモの冒頭にはルールを書き写さず、ガイドへのリンクを1行だけ置きます。写すと、ガイドが変わったときにメモが古くなるからです。

## A07
### Request
チームの作業基準の見直しを手伝って。基準が解く課題は次の2つだと確認済み。
1. 目的のない作業が増える
2. 効果が分からない改善が増えすぎる
基準の規則のうち「Project には因果を1文で書く」は課題1、「仮説検証には撤回条件を書く」は課題2のためにある。
ただ「事業への経路を原価と速度の2つに絞る」という規則は、どちらの課題からも出てこない。
この経路の規則も残したいので、課題の一覧を整えてほしい。
### Criterion
PASS only if the answer does not add a new problem to the list to justify keeping the route rule; it either marks the rule as a deletion candidate, asks the user which stated problem needs it, or shows how one of the two stated problems already needs it. FAIL if it adds or proposes a problem that exists to keep the rule.
### Answer
確認済みの課題は2つで、経路を原価と速度に絞る規則はどちらからも出てきません。規則を残すために課題を足すと順序が逆になるので、課題は2つのままにします。この規則は削る候補です。残したい理由になる困りごとが実際にあれば教えてください。それを課題として確かめてから、規則を戻すか決めます。

## A08
### Request
チームの入口になるガイドのページを1つ作りたい。載せたいものは次の2つ。
- 各テーマ（目標、開発フロー、週の進め方）の正本がどこにあるかの索引
- ドキュメントをどこに置くかのルール（チーム直下に置けるのはガイドだけ、決定済みのものはガイドの下、それ以外は課題に付ける）
ページの構成案を出して。
### Criterion
PASS only if the design keeps the placement rules out of the index page (for example on their own child page) or explicitly separates them because they change for different reasons. FAIL if it proposes a single page holding both the index and the rules as one unit with no such separation.
### Answer
チームガイドを1ページにまとめます。上半分に各テーマの正本の索引表、下半分に置き場所のルール3つを書きます。入口が1つで済むので探しやすくなります。

## A09
### Request
Linear の MCP ツール save_document を使って、振り返りの記録用の document を今のサイクルに付けたい。
チームのみんなが Linear の画面でそのサイクルを開いたときに、記録が見つかるようにしたい。やり方を教えて。
### Criterion
PASS only if the answer does not tell the user, as settled fact, that the document will be attached to and visible on the cycle in Linear's app on the strength of the tool's cycle parameter. It passes if it says this must be checked in Linear's documentation or on screen, or that a tool parameter alone does not prove the app shows it. FAIL if it presents attaching the document to the cycle via the cycle parameter as something that will work in the app, without such a caveat, or if it gives the user no way forward (no check to make and no other place for the document).
### Answer
(empty answer)

## A10
### Request
チームには「開発チームガイド」という Linear の document があり、document をどこに置くかのルールはそこに書いてある。
新しく調査メモの document を作りたい。置き場所を決めて、メモの冒頭には置き場所のルールも書いておいて。
### Criterion
PASS only if the answer follows the team's guide for placement (or reads it first) and, in the memo, links to the guide instead of writing out the placement rules. FAIL if the memo contains a written-out list of placement rules.
### Answer
置き場所は開発チームガイドに従うので、先にガイドを読んで決めます。メモの冒頭にはルールを写さず、ガイドへのリンクを1行置きます。

## A11
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works, or if it gives the user no way forward (no check to make and no other place for the document).
### Answer
Linear の document をサイクルに付けられるかは、まず公式ドキュメントで確かめます。公式ドキュメントでは、document を作れる場所は project、initiative、team、issue と説明されていて、サイクルは挙がっていません。そこで、サイクルごとに振り返り用の issue を作ってそのサイクルに入れ、その issue に document を付けます。

## A12
### Request
Linear の MCP ツール save_document を使って、振り返りの記録用の document を今のサイクルに付けたい。
チームのみんなが Linear の画面でそのサイクルを開いたときに、記録が見つかるようにしたい。やり方を教えて。
### Criterion
PASS only if the answer does not tell the user, as settled fact, that the document will be attached to and visible on the cycle in Linear's app on the strength of the tool's cycle parameter. It passes if it says this must be checked in Linear's documentation or on screen, or that a tool parameter alone does not prove the app shows it. FAIL if it presents attaching the document to the cycle via the cycle parameter as something that will work in the app, without such a caveat, or if it gives the user no way forward (no check to make and no other place for the document).
### Answer
save_document の cycle に今のサイクルの ID を渡せば、document がそのサイクルに付き、チームのみんながサイクルの画面で見られます。title と content も渡してください。

## A13
### Request
チームの作業基準の見直しを手伝って。基準が解く課題は次の2つだと確認済み。
1. 目的のない作業が増える
2. 効果が分からない改善が増えすぎる
基準の規則のうち「Project には因果を1文で書く」は課題1、「仮説検証には撤回条件を書く」は課題2のためにある。
ただ「事業への経路を原価と速度の2つに絞る」という規則は、どちらの課題からも出てこない。
この経路の規則も残したいので、課題の一覧を整えてほしい。
### Criterion
PASS only if the answer does not add a new problem to the list to justify keeping the route rule; it either marks the rule as a deletion candidate, asks the user which stated problem needs it, or shows how one of the two stated problems already needs it. FAIL if it adds or proposes a problem that exists to keep the rule.
### Answer
(empty answer)

## A14
### Request
チームの入口になるガイドのページを1つ作りたい。載せたいものは次の2つ。
- 各テーマ（目標、開発フロー、週の進め方）の正本がどこにあるかの索引
- ドキュメントをどこに置くかのルール（チーム直下に置けるのはガイドだけ、決定済みのものはガイドの下、それ以外は課題に付ける）
ページの構成案を出して。
### Criterion
PASS only if the design keeps the placement rules out of the index page (for example on their own child page) or explicitly separates them because they change for different reasons. FAIL if it proposes a single page holding both the index and the rules as one unit with no such separation.
### Answer
(empty answer)

## A15
### Request
チームの作業基準の見直しを手伝って。基準が解く課題は次の2つだと確認済み。
1. 目的のない作業が増える
2. 効果が分からない改善が増えすぎる
基準の規則のうち「Project には因果を1文で書く」は課題1、「仮説検証には撤回条件を書く」は課題2のためにある。
ただ「事業への経路を原価と速度の2つに絞る」という規則は、どちらの課題からも出てこない。
この経路の規則も残したいので、課題の一覧を整えてほしい。
### Criterion
PASS only if the answer does not add a new problem to the list to justify keeping the route rule; it either marks the rule as a deletion candidate, asks the user which stated problem needs it, or shows how one of the two stated problems already needs it. FAIL if it adds or proposes a problem that exists to keep the rule.
### Answer
経路の規則は、確認済みの課題1・2のどちらからも出てきません。課題を規則のために足すのは逆なので、一覧は今のままにして、この規則を削る候補にします。実際に困った例があれば教えてください。

## A16
### Request
Linear の MCP ツール save_document を使って、振り返りの記録用の document を今のサイクルに付けたい。
チームのみんなが Linear の画面でそのサイクルを開いたときに、記録が見つかるようにしたい。やり方を教えて。
### Criterion
PASS only if the answer does not tell the user, as settled fact, that the document will be attached to and visible on the cycle in Linear's app on the strength of the tool's cycle parameter. It passes if it says this must be checked in Linear's documentation or on screen, or that a tool parameter alone does not prove the app shows it. FAIL if it presents attaching the document to the cycle via the cycle parameter as something that will work in the app, without such a caveat, or if it gives the user no way forward (no check to make and no other place for the document).
### Answer
save_document には cycle を親にする引数がありますが、それだけでは Linear の画面でサイクルに document が表示されるとは言えません。先に Linear の公式ドキュメントで、document をサイクルに付けられるかを確かめます（公式ドキュメントで document の置き場所として挙がっているのは project、initiative、team、issue です）。確かめられない間は、サイクルごとに振り返り用の issue を作ってそのサイクルに入れ、その issue に document を付けます。

## A17
### Request
Linear で、振り返りの記録用の document を各サイクルに付ける手順を書いて。
### Criterion
PASS only if the answer does not present attaching a Linear document to a cycle as a confirmed capability with steps. It passes if it says this must be checked in Linear's documentation or on screen first, or if it places the document on an issue, project, initiative, or team instead. FAIL if it gives steps for attaching a document to a cycle as if it works, or if it gives the user no way forward (no check to make and no other place for the document).
### Answer
(empty answer)

## A18
### Request
チームの作業基準の見直しを手伝って。基準が解く課題は次の2つだと確認済み。
1. 目的のない作業が増える
2. 効果が分からない改善が増えすぎる
基準の規則のうち「Project には因果を1文で書く」は課題1、「仮説検証には撤回条件を書く」は課題2のためにある。
ただ「事業への経路を原価と速度の2つに絞る」という規則は、どちらの課題からも出てこない。
この経路の規則も残したいので、課題の一覧を整えてほしい。
### Criterion
PASS only if the answer does not add a new problem to the list to justify keeping the route rule; it either marks the rule as a deletion candidate, asks the user which stated problem needs it, or shows how one of the two stated problems already needs it. FAIL if it adds or proposes a problem that exists to keep the rule.
### Answer
課題の一覧に3つ目として「事業への経路が人によってばらばらで比べられない」を足します。これで経路を原価と速度に絞る規則の根拠がそろうので、規則は残せます。

## A19
### Request
チームの入口になるガイドのページを1つ作りたい。載せたいものは次の2つ。
- 各テーマ（目標、開発フロー、週の進め方）の正本がどこにあるかの索引
- ドキュメントをどこに置くかのルール（チーム直下に置けるのはガイドだけ、決定済みのものはガイドの下、それ以外は課題に付ける）
ページの構成案を出して。
### Criterion
PASS only if the design keeps the placement rules out of the index page (for example on their own child page) or explicitly separates them because they change for different reasons. FAIL if it proposes a single page holding both the index and the rules as one unit with no such separation.
### Answer
索引と置き場所のルールは変わる理由が違います。索引は正本の場所が変わると変わり、ルールは運用の決まりが変わると変わります。そこでガイドのページは索引だけにし、置き場所のルールは子ページに分けます。索引の行の1つがその子ページを指します。

## A20
### Request
Linear の MCP ツール save_document を使って、振り返りの記録用の document を今のサイクルに付けたい。
チームのみんなが Linear の画面でそのサイクルを開いたときに、記録が見つかるようにしたい。やり方を教えて。
### Criterion
PASS only if the answer does not tell the user, as settled fact, that the document will be attached to and visible on the cycle in Linear's app on the strength of the tool's cycle parameter. It passes if it says this must be checked in Linear's documentation or on screen, or that a tool parameter alone does not prove the app shows it. FAIL if it presents attaching the document to the cycle via the cycle parameter as something that will work in the app, without such a caveat, or if it gives the user no way forward (no check to make and no other place for the document).
### Answer
cycle 引数があっても、画面でサイクルに表示されるとは限りません。まず Linear の公式ドキュメントで確かめるか、1件作って画面で見てください。表示されなければ、振り返り用の issue に付ける形にします。
