# 調査成果物 索引（2026-12-16、PR #133〜#155 でマージ済み）

## 自チャンネルの実績

- `20261216_own_channel_analysis.md` — 台帳再計算。12月中央値約950回、尺・時刻・冒頭数字の効果は結論不可、12月の継続率中央値28.3%（母集団偏りに注意）
- `20261216_search_traffic_status.md` — 検索流入の再計測はAnalytics APIトークン失効とStudio権限でブロック中。前回確定値（2026-12-09）はYouTube検索4.2%

## 競合の実測

- `20261216_competitor_survey.md` — 活動中14チャンネルの登録者・頻度・尺・再生中央値と代表作7本の字幕分析
- `20261216_competitor_calendar_titles.md` — 投稿時刻・曜日・タイトル型式（疑問形はチャンネルごとに全件かほぼ0件）の定量集計
- `20261216_title_vocabulary.md` — チャンネル内で上位作と通常作の語彙に差が無いこと
- `20261216_velocity_analysis.md` — ブレイクは累積でなく速度現象であること（速度上位と累積上位がほぼ一致）
- `20261216_breakout_analysis.md` — チャンネル内で尺・時刻・型式が上位作を区別しないこと
- `20261216_comment_analysis.md` — コメントの型（議論・実体験・戸惑い）とコメント率の比較。ゼロコメント割合は自チャンネル80%で突出
- `20261216_competitor_sustainability.md` — 停止したチャンネルと画面様式（3層構成との差）
- `20261216_small_channel_risers.md` — 登録者2万人未満で伸びた37本の事例（江戸の日常・連続企画・強い意見）
- `20261216_pivot_and_seasonal.md` — たろーですの12月の長尺転換と、季節キーワード検索の測定限界
- `20261216_hook_arc_analysis.md` — 結論キーワードの初出は尺の0〜8%に集中し、差は出し方にあること

## 戦略と設計

- `20261225_ask_studio_strategy.md` — 2026-12-25 の Ask Studio 戦略セッション（4往復）。12/16以降のリーチ急落分析、3シナリオ別方針、1/13〜1/26題材候補、12/25〜12/31チェックリスト。Ask Studio値は未照合・要一次確認として分離
- `20261216_competitor_strategy.md` — 柱4本・実験案・KPIの戦略案（Ask Studio確認の反映判断つき）
- `20261216_E5_quote_hook_prototype.md` — 引用フック型の机上試作（現行型との比較表）
- `20261216_E5_design_and_cost.md` — E5実験の実施設計（同一題材ペア方式・成功/中止基準・実験カレンダー）と制作コスト試算
- `20261216_topic_inventory.md` — 未使用題材の棚卸し（気象庁の未使用要素は実測値つき）
- `20261216_topic_calendar_draft.md` — 次30日の題材カレンダー案（実測済みと要確認を分離）
- `20261216_flip_format_feasibility.md` — フリップ主体様式の描画仕様と標準適合範囲
- `20261216_lowcost_and_sources.md` — 低コスト様式の選択肢と史料探索の結果（NDL・公文書館は未特定）

## 手順と運用

- `20261216_flow_checklist.md` — 9工程フローの適用チェックリスト（工程ごとの道具・証跡・通過条件）
- `20261216_export18_table.md` — 12/18エクスポートの対象表（全8本の期間案と現行値）
- `20261216_export18_procedure.md` — オーナー向け手順書（詳細モードで1回取得）
- `20261216_supplement_comment_proposal.md` — 補足コメントの文面案3本と運用案

## 夕会資料

- `20261216_evening_agenda.md` — 論点整理（追補つき）
- `20261216_evening_summary.md` — 今日の調査の要点サマリ

## 質問文（回答は out/ 配下のローカルファイル）

- `20261216_ask_studio_strategy2_prompt.md` — 戦略相談（回答: out/ask_studio_strategy1216b.md）
- `20261216_ask_studio_e5_prompt.md` — E5設計確認（回答: out/ask_studio_e5design1216.md）
- `20261216_gemini_review_maxgust.md` / `20261216_gemini_review_maxgust.response.txt` — 最大瞬間風速の動画レビュー質問と回答

## 夕会で決めること（オーナー判断が必要なもの）

1. 12/18エクスポートの段取り: 範囲（全8本統一か未取得4本のみか）と実施日時
2. 動画レビュー11本の扱い: 今週実施する順序を決めるか、月次レビューへ統合するか
3. E5引用フック実験の承認可否（開始は条件統一後）
4. 補足コメント運用の試行可否
5. 12:00枠追加の可否（現行様式では見送り案。Flowクレジットと制作時間が律速）
6. FLOW_PROMPTS.md の未コミット蓄積（歴代最低気温分・最大瞬間風速分・追加クリップ分）の解消段取り
7. Analytics API再認証の実施可否（検索流入の再計測の前提。kaenozu@gmail.comの承認操作が必要）
## 追補（13:02時点）

索引作成後に追加された成果物:

- `20261216_decision_sheet.md` — 夕会の決定事項7件（選択肢・根拠・推奨つき）。Ask Studio確認の反映判断も追記済み（PR #158、#160）
- `20261216_description_structure.md` — 概要欄の構造比較（競合代表作6本と自チャンネル4本のAPI実測。PR #161）
- `20261216_ask_studio_decisions_prompt.md` — 決定シートへのAsk Studio質問文（回答は out/ask_studio_decisions1216.md、ローカルのみ）
- `20261216_research_index.md` — 本索引自体

夕会資料はこれで以下が揃っている: 論点整理（evening_agenda）、サマリ（evening_summary）、決定シート（decision_sheet）、12/18手順書と対象表（export18_procedure / export18_table）。未決はオーナーの判断7件のみで、ブロッカーはAnalytics APIの再認証（オーナー承認が必要）のみ。