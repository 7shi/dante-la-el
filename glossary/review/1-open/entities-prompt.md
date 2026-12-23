この指示書は dante-glossary/entities-prompt.md です (パスは ~/docs/hypercomplex/ からの相対パス)。

dante-glossary/entities.tsv は、ダンテ『神曲』の固有名 (人物、場所、集団、神、生き物、天体、作品など) の英語の説明の草稿です。1 行が 1 件 (1,248 行) で、同じ項目について 2 つのモデルが書いた説明が並んでいます。reference を正しいものとして、draft の説明が実質的に誤っている行を見つけてください。誤りとした行だけを別のモデルで作り直します。

列:
- id: 通し番号。
- name, class: イタリア語の名前と分類。
- verses: その項目が出る詩行 (最大 4 か所、「 / 」区切り)。名前でなく言い換えで指していることもある。[ ] の中は底本の異同についての注で、詩行ではない。
- draft: 判定する説明。「英語名: 説明」の形。
- reference: 正しいとみなす説明。形式は同じ。
- verdict: 空欄。ok か wrong を書く。
- reason: 空欄。wrong のときだけ、理由を日本語で短く書く。ok なら空のままにする。

wrong とするもの:
- 別の人物、場所、物を指している (同名の別人、何世かの違いを含む)。
- 英語名が違うもの、または別のものを指す名前になっている。
- 事実に反する説明がある: 年代、続柄、地位、場所、天球の順序、神話や聖書での役割、『神曲』の中での居場所や役割など。reference に書かれていない事柄でも、明らかに誤りなら wrong とする。

ok とするもの:
- 言い換えや、書いてある事柄の選び方の違い。draft のほうが短い、詳しくないというだけのもの。
- 英語名の表記の違い (St / Saint、綴りの異形、the の有無)。
- 年代の数年の差で、史料や学説によって分かれるもの、または「頃」「probably」と断ってあるもの。
- reference と draft で事実が食い違わず、どちらも正しいもの。

例:
| name | draft | reference | verdict | 理由 |
| :--- | :--- | :--- | :--- | :--- |
| Noè | Noah: patriarch who built the ark and survived the Flood in Genesis | Noah: Biblical patriarch who survived the Flood with his family in the ark and received God’s covenant signified by the rainbow | ok | 詳しさの違いだけ |
| San Paolo | Paul: apostle of Jesus, missionary and author of the Pauline epistles | St Paul: First-century apostle to the Gentiles, originally Saul of Tarsus, missionary and author of several New Testament epistles | ok | |
| Tebaldo | Theobald I of Navarre: … | Theobald II of Navarre: … | wrong | 1世でなく2世 |

迷ったときは、draft を読んだ人が誤った事実を覚えることになるなら wrong、そうでなければ ok とします。

書き込み方:
- dante-glossary/entities.tsv の verdict と reason の列だけを書き換える。ほかの列、1 行目の見出し、行の順序と数は変えない。タブ、改行、引用符による囲みを入れない。
- スクリプトの規則で機械的に決めず、1 行ずつ読んで決める。ファイルへの書き込みにスクリプトを使うのはよい。
- ファイル全体を一度に読まず、数百行ずつ読んで決め、そのつど書き込む。どの行まで済んだかを報告する。
- 最初から最後まで同じ丁寧さと同じ基準で判定する。読まずに ok としない。
- 終わったら、ok と wrong の件数と、迷った行の id を報告する。
