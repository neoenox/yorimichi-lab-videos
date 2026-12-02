# 2026-12-02 当日ニュースのショーツ候補
2026-12-02 に候補1を制作決定。slug は `wsts_semiconductor_18t`。

情報収集日: 2026-12-02。検索は web_search を使用（`agent-reach` CLI は出力なしで終了コード1、`mcporter` 未検出のためバックエンド不可）。

既出チェック: `docs/`, `shorts/`, `data/` を「エゾシカ／消費動向調査／半導体市場／最高裁／電磁的記録」等で grep し既出なし。同日の `bonus_heikin_2026`、`giin_teisu_31`、前日の `shitsugyoritsu_2026_10` は既出のため除外。書道の無形文化遺産登録も `shodo_heritage` で既出のため除外した。

## 候補1: 半導体市場が1.8兆ドル（WSTS 秋予測）

- slug 案: `wsts_semiconductor_18t`
- 問い: 「半導体市場、1年で2倍以上になったって本当？」
- 結論の方向性: 売上高の伸びは出荷数量ではなく、AI向けメモリー需要と価格上昇が主因。予測値であり確定実績ではない。
- 一次資料（確認済み、2026-12-02 に原文確認）: WSTS Autumn 2026 Forecast（2026-12-01）。2026年は前年比127%増の1.8兆ドル、春予測から約2920億ドル上方修正。メモリーは約345%増で初の1兆ドル超、ロジックは55%増の4640億ドル。2027年は44.1%増の約2.6兆ドル。
  - https://www.wsts.org/76/Global-Semiconductor-Market-More-Than-Doubles-to-18T-in-2026-Projected-to-Reach-26T-in-2027
  - 日本語掲載: https://wsts.tsia.org.tw/PageDetail.aspx?pageID=1702
- 注意: 「市場が倍以上」は金額の予測。個数が同じ割合で増えたという意味にしない。

## 候補2: 消費者態度指数34.5、3か月連続低下（内閣府・当日14時公表）

- slug 案: `shouhi_taido_345`
- 問い: 「消費者の機嫌、なぜ3か月続けて下がっている？」
- 結論の方向性: 指数を構成する4項目すべてが前月比マイナス。一方、1年後の物価が上昇すると見込む人は約9割。
- 一次資料（確認済み、2026-12-02 に原文確認）: 内閣府経済社会総合研究所「消費動向調査 令和8年11月実施分 結果の概要」。消費者態度指数34.5（前月差▲0.5、9月▲0.1・10月▲0.4に続く3か月連続低下）。暮らし向き32.8（▲0.4）、収入の増え方39.7（▲0.7）、雇用環境38.9（▲0.5）、耐久消費財の買い時26.7（▲0.1）。1年後の物価「上昇する」計89.9%（前月差▲0.9ポイント）。基調判断は下方修正。
  - https://www.esri.cao.go.jp/jp/stat/shouhi/gaiyou.pdf （毎月上書きされるため制作時に再確認）
  - 統計表一覧: https://www.esri.cao.go.jp/jp/stat/shouhi/shouhi.html
- 注意: 索引は「今後半年間の見通し」を聞いた値で、実際の消費額ではない。

## 候補3: エゾシカ「初の100万頭超」のカラクリ

- slug 案: `ezoshika_100man`
- 問い: 「エゾシカが100万頭超？ 道の公式推計は71万頭なのに」
- 結論の方向性: 従来の推計は統計の少ない南部地域（函館など）を含めていなかった。全域を初めて含めた推計で区間の上限は100万頭を超える。
- 確認済み一次資料: 北海道庁「令和7年度エゾシカ推定生息数」（2026-11-26）。71万頭・前年比▲2万頭で、南部地域は同表の令和7年度欄が5〜21万頭（1〜4万頭は平成23年度の値）。
  - https://www.pref.hokkaido.lg.jp/ks/skn/suiteiseisokusuu.html
  - https://www.pref.hokkaido.lg.jp/fs/1/3/2/5/5/4/8/1/_/HP_R7%E3%82%A8%E3%82%BE%E3%82%B7%E3%82%AB%E6%8E%A8%E5%AE%9A%E7%94%9F%E6%81%AF%E6%95%B0%E7%AD%89_2601126%E4%BF%AE%E6%AD%A3.pdf
  - 有識者会議 資料1（2026-08更新）: 令和7年10月末時点の地域別補正個体数は東部25〜46万、北部16〜31万、中部19〜41万、南部5〜21万頭。https://www.pref.hokkaido.lg.jp/fs/1/3/2/2/1/3/5/1/_/01_%E8%B3%87%E6%96%991_R7%E3%82%A8%E3%82%BE%E3%82%B7%E3%82%AB%E5%80%8B%E4%BD%93%E6%95%B0%E6%8C%87%E6%95%B0%E7%AD%89%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6.pdf
- 未確認: 「79万〜116万頭」という区間の原件（有識者会議の新たな公表資料）は道のページに未掲載。報道のみ（https://www.uhb.jp/news/single.html?id=64004 ）。数字を台本に使う前に一次資料の追跡が必要。

## 候補4（条件付き）: 最高裁がスマホ記録提供命令を違法判断

- slug 案: `denji_kiroku_shitei`
- 問い: 「スマホのロック解除だけさせる令状は合法？」
- 結論の方向性: 最高裁第1小法廷が違法として令状請求を退けた。制度自体は合憲。
- 報道で確認: 2026-11-30付決定、裁判官5人一致。5月施行の電磁的記録提供命令で初判断。
  - https://newsdig.tbs.co.jp/articles/-/3127176?display=1
  - https://www.jiji.com/jc/article?k=2026120200345&g=soc
- 未確認: 裁判所が公表する決定原文と事件番号を確認できず。法的な金額・効果を断定する前に一次資料が必要。

## 却下・保留

- ボーナス平均、完全失業率、議員定数31削減、書道の無形文化遺産は既出のため制作しない。
- エゾシカと最高裁は一次資料の不足が解消されるまで `needs_research`。半導体と消費動向は `brief.yaml` 作成に進める状態。

## 追加調査（同日・ニュース再取得）

- 検索バックエンド: `tools.websearch` は HTTP 402、`agent-reach doctor --json` は出力なし、`mcporter` 未検出。`fetch("https://r.jina.ai/<URL>")` は成功し、NHK と MLBPA の記事を取得できた。次回はこの経路を使う。
- NHK トップニュース再取得: https://news.web.nhk/newsweb/

### 追加候補A（推奨・一次資料確認済み）: MLB のロックアウト

- slug 案: `mlb_lockout_2026`
- 問い: 「大リーグの『ロックアウト』って、選手がストライキしたの？」
- 結論の方向性: 逆。交渉決裂を受けて **オーナー側が** 労使活動を止めたもの。NHK は「労使に関わる活動をすべて止める」、MLBPA は "MLB owners initiated a lockout" と表現している。
- 一次資料（2026-12-02 に原文確認）: MLBPA プレスリリース 2026-12-01「MLB Players Stand United Amid Owners' Decision to Shut Down Baseball」
  - https://www.mlbplayers.com/press-releases/mlb-players-stand-united-amid-owners-decision-to-shut-down-baseball
- 二次資料: NHK 2026-12-02 09:26（14:25 更新）https://news.web.nhk/newsweb/na/nd-20261202de84787
- 未確認（台本に書かない）: 球団側の声明原文、過去のロックアウト／ストライキの年、日本人選手への具体的影響。

### 追加候補B: クロマグロの大型魚漁獲枠 25% 増

- slug 案: `maguro_quota_25`
- 問い: 「クロマグロの漁獲枠が 25% 増えたって、マグロが 25% 増えたの？」
- NHK 2026-12-02 14:24: https://news.web.nhk/newsweb/na/nd-20261202de84957 （「関係者への取材でわかりました」）
- 未確認: 国際会議の決定文書（水産庁／ICCAT）。一次資料が取れるまで `needs_research`。

### 追加候補C（一次資料確認済み・ユーザー希望）: ウォーレン・バフェット氏の死去（96歳）

- slug 案: `buffett_96`
- 問い案: 「『投資の神様』と呼ばれたバフェット氏、本人はどう呼ばれたかった？」
- 結論の方向性: 追悼文でグレッグ・アーベルは「how he wished to be remembered」の問いに、バフェットが父と同じ言葉 **teacher（教師）** を選んだと書いている。世間の「投資の神様」に対して、本人は教える人でありたかった。
- 一次資料（2026-12-02 に原文確認）:
  - バークシャー公式発表 2026-12-01「Berkshire Hathaway Announces the Passing of Warren E. Buffett, its Chairman Emeritus」: 96歳で死去、Chairman Emeritus だった。https://www.berkshirehathaway.com/dec0126.pdf
  - 同発表に添付されたアーベルの追悼文 "Warren Buffett, The Great American": "Asked once how he wished to be remembered, Warren chose the same word he used for his father: teacher."／「知識を抱え込まずに与え続けた」／1965年に業績不振のニューイングランド系繊維工場を引き継いだ（創業ではない）。
  - 2026-11-16 サンクスギビング・メッセージ: 6,150 A株を B株9,225,000株に転換して4財団へ寄付。「親切は無償で貴重、しかも Charlie と私が買ったどの資産より複利で増える」と書いている。https://www.berkshirehathaway.com/news/nov1626.pdf
  - 2026-09-18 発表: Chairman Emeritus 就任（取締役は留任）、ハワード・バフェットが会長就任、アーベルがCEO。「Father Time always wins」。https://www.berkshirehathaway.com/news/sep1826.pdf
  - ニュース一覧: https://www.berkshirehathaway.com/news/2026news.html
- 二次資料: NHK 2026-12-02 08:25（14:43 更新）https://news.web.nhk/newsweb/na/nd-20261202de84773 （「投資の神様」と呼称）
- 注意: 「teacher」はアーベルが追悼文で伝えた逸話であり、本人の肉声・録音ではないと明記する。資産額・投資成績・「一度も損をしたことがない」等の未確認数字は書かない。

### 既出チェック

- `docs/`, `shorts/`, `data/`, `scripts/` を「ロックアウト／大リーグ／クロマグロ／バフェット／漁獲枠」で検索し、既出なし。
- 候補2（消費動向調査）は引き続き制作可能（一次資料確認済み）。
