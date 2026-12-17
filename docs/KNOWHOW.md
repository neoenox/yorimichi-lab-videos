# ノウハウの入口（まずこれを読む）

更新日: 2026-12-16（競合調査と戦略の更新）。**制作で分かったことは必ず git に残す**（AGENTS.md）。この文書は「どこに何が書いてあるか」の索引。

**新しいスクリプト・パイプライン・spec 生成を書く前に [`AUTHORITATIVE_IMPLEMENTATIONS.md`](AUTHORITATIVE_IMPLEMENTATIONS.md)（標準実装の権威表）を引く。** エントロピー統治の進捗・凍結一覧・未決事項は [`entropy/`](entropy/PROGRESS.md)（PROGRESS.md・TASKS.md・SURVEY・ADR・frozen_scripts.txt）。機械ゲートは `scripts/entropy_check.py`（CI: `entropy-check.yml`、pre-commit にも組込済み）。

寿司長尺（private）の公開前レビュー：主張ごとの根拠と未確認範囲、公開保留の判断（2026-12-03）は [`themes/20270224_sushi/08_fact_check.md`](themes/20270224_sushi/08_fact_check.md)。
2026-12-07 に Ask Studio へ戦略を聞き、Studio画面確認値とAI回答を分離して戦略文書へ反映した経緯は [`CHANNEL_STRATEGY_20261207.md`](CHANNEL_STRATEGY_20261207.md)。入力プロンプトは [`research/20261207_ask_studio_strategy_prompt.md`](research/20261207_ask_studio_strategy_prompt.md)。
2026-12-09 の戦略更新は [`CHANNEL_STRATEGY_20261209.md`](CHANNEL_STRATEGY_20261209.md)。画面確認値（4.2万回・132.2時間・登録65）と Ask Studio 回答（継続率・流入元）を分離し、**流入元が画面カード（検索54%）とAI回答（ショートフィード93.75%）で食い違う**点を未解決として記録した。のちに詳細モードのトラフィック ソース表（ショート フィード 40,213＝93.8% / 検索 1,813＝4.2%）で**AIの数字が正しい**と確定した。プロンプトは [`research/20261209_ask_studio_strategy_prompt.md`](research/20261209_ask_studio_strategy_prompt.md)。`scripts/ask_studio.py` は複数行の質問で本文照合に失敗していたため、空白正規化して照合するよう修正（Playwright は 1.65.3 へ更新。1.58 は Chrome 158 の `Browser.setDownloadBehavior` 変更で `connect_over_cdp` が失敗する）。**1.65.3 でも Chrome 158 では同じエラーになるため、`ask_studio.py` は `launch_persistent_context` に自動で切り替える**（CDP 用 Chrome は閉じておく）。
2026-12-16 の競合調査と戦略は [`research/20261216_competitor_survey_strategy.md`](research/20261216_competitor_survey_strategy.md)。`agent-reach doctor` は今回も失敗（`ModuleNotFoundError: agent_reach`）し、`uvx yt-dlp`＋YouTube Data API で実測した（「歴史 雑学」検索は429で発見漏れあり）。要点: ①登録者数とShorts再生は無関係（ぼっちの休み時間は登録1,100人で直近30本の中央値22,385回、たろーですは登録151,000人で直近Shorts中央値2,264回）②自チャンネルの約1,000回天井は尺別・タイトル長別でも差が無く、継続率が中央値28.7%まで改善しても破れていない③突破した小規模競合の共通点は「0秒に映像の異常／実験／史料の引用文を置く」ことで、極秘戦史（登録1,190人・1日3本・引用文タイトル）と技あり（登録2,940人・実験映像23秒で18万回）が同規模の対照。戦略は題材選定への「0秒で見せられるか」スコア追加と、実験E5（冒頭の型）・E6（30〜33秒）・E7（短タイトル）の新設提案で、**ルール変更を伴う実験はオーナー承認後に別slugで検証**する。NEXT4 #1 人口は12/15公開で約16時間・971回。
**「視聴を継続（Stayed to watch）」は Analytics API に無い**。Studio の詳細モード（詳細モード → 表に指標を追加 → 該当指標 → 現在のビューをエクスポート）で zip を書き出し、`python scripts/studio_export.py <zip> --apply` で台帳の `studio_retention` 列に入れる（2026-12-09 に73本を取り込み。全体の中央値 23.26%、尺45秒以下 23.42% / 46〜60秒 22.91% / 61秒以上 29.79%、12:00枠 22.17% / 20:00枠 23.87%）。**Polymer のチェックボックスは自動操作を受け付けない**ので、指標の選択と書き出しだけは人がやる（1分）。
Ask Studio の48時間値（8本・2026-12-16 15:02取得）と台帳値の照合は [`research/20261216_askstudio_vs_ledger_reconciliation.md`](research/20261216_askstudio_vs_ledger_reconciliation.md)。4本は平均視聴率が API 値と完全一致したが、月のはなし（242.16% vs 51.74%）と新幹線（52.73% vs 66.02%）は大きく食い違い、**AI 回答を台帳に反映してはならない**実例。**19:59 に Studio 詳細モードで画面照合して解決**: 新幹線 12/12〜12/14 は継続51.0%（台帳51.02%で訂正不要）、月 12/13〜12/15 は継続47.3%（台帳32.48%を**訂正**。旧値は12/12〜12/14集計の期間ずれ）。画面の「公開後」を読むと Ask Studio の回答に近づくため、**AI は指定期間を守っていない可能性が高い**。詳細モードの期間は「カスタム」で日付入力、指標は「視聴を継続」「平均視聴割合」を追加して読む。12/18エクスポートの準備は [`research/20261216_export18_procedure.md`](research/20261216_export18_procedure.md) に8本それぞれの期間・epoch URL・基準値を記載。**一括期間（12/12〜12/17）の値は48時間値として使わず、動画ごとの「公開日〜公開2日後」で読む**（月で1日差14.8ptの実例あり）。Ask Studio は期間を曖昧に書くと「公開後」の値を答えるが、**日付を `YYYY/MM/DD〜YYYY/MM/DD` で明示して「他期間を混ぜない」と書くと正確だった**（日比谷 13.55%/162.16% が画面 13.6%/162.2% と一致）。Ask Studio 回答でも画面で1点照合してから台帳へ反映する。
計測台帳の作り方と10分ルーティンは [`SHORT_METRICS_LEDGER.md`](SHORT_METRICS_LEDGER.md)（`scripts/yt_api.py stats --csv data/short_ledger.csv` → `due48` → `audit`。手入力列は video_id で引き継ぐ。アップロード プレイリストの重複は video_id で除去）。台帳に `publishAt` が無いのに公開済みだった2本（`short_jyoya_108` 272回・`shitsugyoritsu_2026_10` 126回）をこの作業で修正した。
非公開77本の分類（予約済み12 / 未公開40 / 台帳に無い9 / 旧版7 / superseded 5 / 公開後に非公開化4）は [`PRIVATE_VIDEO_AUDIT_20261209.md`](PRIVATE_VIDEO_AUDIT_20261209.md)。12/12 に3本・うち2本が 00:00 予約だった枠外の実例もここにあり、**2026-12-09 09:12 に API で 12/12 12:00 / 12/13 12:00 へ移して解決済み**（方法は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「予約済み Shorts の公開日時は API で変更できる」節）。
**公開前の音声の機械検査**は `scripts/codex_watch.py` の `audio_report` を再レンダリングなしで呼ぶ（`tools/ffmpeg/bin` を PATH へ）。予約済み5本の実測と、再レンダー後に古い AI 指摘を再測定せず残す落とし穴は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「予約済み Shorts の音量・字幕を再レンダリングせずに機械検査する」節（2026-12-09）。
12/15〜12/21 の題材14本（江戸4 / 統計3 / お金3 / 天文2 / 地理2、冒頭数字つき、一次資料の当たり）は [`TOPICS_20261215.md`](TOPICS_20261215.md)。数字の確認済み・未確認を列で分けてある。
**次の4本（12/15〜12/18）の作り方は [`NEXT4_PLAN_20261209.md`](NEXT4_PLAN_20261209.md)**（N1〜N6）。順番は 人口 → 65歳以上 → 台風の名前 → 台風の発生数、枠は 20:00、尺は 45秒以内、冒頭は「問い＋数字」、48時間の判定は継続≥30% かつ 平均視聴率≥55% を勝ちとする。Ask Studio は「#1#2 は45〜52秒」と提案したが、`shorts-standard/` の30〜45秒を勝手に緩めないため上限45秒にした。
**公開計画と判断（D1〜D6）は [`PUBLISH_PLAN_20261209.md`](PUBLISH_PLAN_20261209.md)**。在庫4本のうち `bg-check` を通るのは `buffett_96` だけで、残り3本は「静止画背景（v1.2 違反）」か「data spec 無し」で**在庫ではない**ことが判明したため、12/15 以降は「20:00 の1本/日」を基本にし、12:00 は在庫がある日だけにする。E2改は停止維持・E4新は 12/15 以降の新規から採用。計測の穴（`retention_48h` が 242本中 0件、48時間値の記入待ち19本）もここに書いた。
**Ask Studio と2往復議論して決めた戦略は [`STRATEGY_DECISION_20261209.md`](STRATEGY_DECISION_20261209.md)**（S1〜S8）。要点: ①12:00 枠は弱くない（同日の 12:00/20:00 を比べると 11月中旬までは 12:00 が勝つ日が多い。11/25 以降の低調は「整理型＋全体不調期」）— Ask Studio の「12時台120回 vs 20時台967.5回」は事実だが時間帯の効果とは言えない、②型（確かめる＋具体数字）を最優先、③尺は 45秒以下に戻す、④**Ask Studio は1往復で3つ撤回した**（ジャンル判定・時間帯差・数字2.2倍）ので返答の数字は自前で再計算できるものだけ採用、⑤Analytics API は `invalid_grant` で使用不可、計測は Studio 詳細モードの手作業。
2026-12-07 の新規 Shorts 4本（fuji / everest / winter / longest_river）のレンダリング、尺の実測と短縮、pre-commit の `claim_ids` 必須、freevideo の所要時間、実フレーム・音声の確認手順、MBS 出典のアーカイブ照合は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「2026-12-07: 新規 Shorts 4本のレンダリングと実フレーム確認」節。
2026-12-07 に APIクォータ(429)とトークン失効で API 投稿が不可になり、Chrome/CDP 9333 の Studio 画面から4本を投稿・字幕・予約した手順（contenteditable への type、日付ピッカー、字幕の file chooser、空字幕ワーニングの再試行）と4本のID・予約は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「2026-12-07: APIを使わずStudioから4本を投稿・字幕・予約」節。
result.json と data/short_*.json は別ゲートで、data spec を外せば CI を通せる実測（2026-12-03、PR #41）は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の同名節。
オープンPRが既に main に反映済みか見分ける方法と、git show の出力切り詰めで知見を消しかけた件（2026-12-03、PR #37）は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の同名節。
古い PR ブランチを force push なしで修復した手順と、CI の paths 触发・pre-commit の誤検知・worktree の git 管理外アセット（2026-12-03、PR #30）は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「古い PR ブランチの修復」節。
2026-11-28の4本（冬至の日の出／江戸の年越しそば／日本一高い山と低い山／風邪と入浴）: 一次資料の確認記録は [`research/20261128_solo_winter_sunrise_sources.md`](research/20261128_solo_winter_sunrise_sources.md)、[`...edo_soba_sources.md`](research/20261128_solo_edo_soba_sources.md)、[`...mountain_extremes_sources.md`](research/20261128_solo_mountain_extremes_sources.md)、[`...cold_bath_sources.md`](research/20261128_solo_cold_bath_sources.md)。いずれも冒頭クリップにAI生成の女性を配置。
4本の採否・尺・動画ID・予約枠・未確認の範囲は [`research/20261128_four_shorts_production.md`](research/20261128_four_shorts_production.md)。
公開前の実フレームQA（音声の機械検査・字幕の折り返し／安全域）は [`research/20261128_prepublication_audio_qa.md`](research/20261128_prepublication_audio_qa.md) と [`research/20261128_prepublication_ui_qa.md`](research/20261128_prepublication_ui_qa.md)。APIで取れる指標とStudio手読みの分離は [`research/20261128_publication_monitoring_plan.md`](research/20261128_publication_monitoring_plan.md)。
公開前QAで見つかった3本の改行修正と、クォータ回復後に行う差し替え手順（旧IDの二重公開回避）は [`research/20261128_prepublication_fix_pending.md`](research/20261128_prepublication_fix_pending.md)。
同一クリップ再利用の解消（2026-11-28〜30、14本の新規背景と2日分割の差し替え計画）は [`research/20261128_clip_reuse_fix.md`](research/20261128_clip_reuse_fix.md)。
新規3本（2026-11-29: 日の入り／秋分の日／台風の進路）の一次資料・台本・進捗は [`research/20261129_three_shorts_production.md`](research/20261129_three_shorts_production.md)、重複チェックは [`research/20261129_three_topics_checklist.md`](research/20261129_three_topics_checklist.md)。
クォータ回復後の差し替え・新規3本アップロードの実行手順と再実行安全なスクリプトは [`research/20261129_quota_execution_runbook.md`](research/20261129_quota_execution_runbook.md)。
- 実行手順が依存するスクリプトは `scripts/` に置いて追跡する。`cache/` は `.gitignore` 済みで fresh clone には無い（2026-11-30 確認）。新ロットアップは `scripts/upload_newlot.py`、予約確認は `scripts/verify_after_replace.py`（12本・旧IDのAPI照合つき）。
2026-11-30の新ロット3本（一番早い日の出／台風の目／津波と高潮）の出典・制作・予定は [`research/20261130_three_shorts_production.md`](research/20261130_three_shorts_production.md)、重複チェックは [`research/20261130_three_topics_checklist.md`](research/20261130_three_topics_checklist.md)。
動画のAIレビューはGoogle AIへアップロードせず、このチャット内のフレーム・kana・specで行う（オーナー指示）。スマホ実機のUI確認も不要。
12本量産の振り返り（失敗原因・再発防止チェックリスト・未完了）は [`research/20261130_retrospective.md`](research/20261130_retrospective.md)。
2026-12-01の当日ニュースShort（完全失業率2.4%＝`shitsugyoritsu_2026_10`）の出典・AI生成動画の背景・確認範囲は [`research/20261201_shitsugyoritsu_short.md`](research/20261201_shitsugyoritsu_short.md)。**最初のクリップの先頭フレームに人物を置くプロンプト**、`freevideo_batch.py` が待ち行列の待ち時間も上限に数えて重複を積む件、`freevideo_api.py`/`freevideo_batch.py` が HEAD に無く commit 2d0dff7 から復元した件は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の同名節。
2026-12-02のボーナス平均Short（`bonus_heikin_2026`）の出典・制作・確認範囲は [`research/20261202_bonus_heikin_short.md`](research/20261202_bonus_heikin_short.md)。`to-spec` が `claim_ids` を写さないこと、ChatGPT画像生成の利用制限とbskでの画像取得、FreeVideoの文字混入時の作り直しは [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の同名節。
2026-12-02の議員定数Short（`giin_teisu_31`）の出典・制作・確認範囲は [`research/20261202_giin_teisu_short.md`](research/20261202_giin_teisu_short.md)。異体字の読み間違い、実尺が45秒を超えた時の詰め方は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の同名節。
2026-12-02の当日ニュースからショーツ候補4件（半導体市場1.8兆ドル／消費者態度指数34.5／エゾシカ100万頭超／最高裁の記録提供命令）を選定。一次資料の確認状況・既出除外・未確認事項は [`research/20261202_news_topic_candidates.md`](research/20261202_news_topic_candidates.md)。エゾシカと最高裁は一次資料未確認のため制作前にもう一度照合する。
描画エンジン `scripts/make_short2.py` と外部 `ytcore` の挙動差（`vid` の動画背景・BGM曲名）は 2026-12-02 に repo 側へ吸収した。同日、標準ゲートが fixture の書き換え（`needs_research` を空にして `ready` 化）で黙って無効化されていた件も修復。**`ready` に上げる前に原文照合の記録を残す**。実測・未実施範囲は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の同名2節。
2026-12-02 オーナー判断で制作標準 **v1.2**: **背景は動画のみ**（静止画の背景は禁止）。静止画は説明のためのフリップ＝前景の資料・図・模式図だけ許可。Shorts は `python scripts/shorts_standard.py bg-check data/short_<slug>.json` で検査（`end: true` / `flip: true` は対象外）。AI生成動画から切り出したframeを背景にしていた既存specは祖父扱い。実測・影響は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の同名節。
人物あり／なし比較Shorts（2026-11-27）: 描画ではローカル `make_short2.py` が `vid` を無視する落とし穴、末尾カードのCTA、ytcore用 `channel.toml` の復元は [`research/20261127_person_experiment_build.md`](research/20261127_person_experiment_build.md)。台本・動画レビューの採否（AI総評に依存せず原文照合で判断）は [`research/20261127_person_experiment_reviews.md`](research/20261127_person_experiment_reviews.md)。
夕焼けShort v10（ピアノ41 → channel.toml 既定のピアノ12へ戻す、v9 の `apply_bgm()` を削除）の手順・BGM混入の相関による確認実測は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「夕焼けShort v10」節。slug は `solo_sunset_v10`。

**2026-12-17 オーナー指示: レビューの「Google AI モード」は Gemini に置き換える（URL は google.com/ai のまま）。台本・プロンプト・動画のレビューは ChatGPT＋Gemini で行い、両AIの同意が取れるまで繰り返す。**
**Google AI（gemini.google.com）への動画レビュー依頼は bsk では添付できない**。bsk の `upload` は `set_file_input_failed / Not allowed`、`drop` も `file_drop_failed`、メニュー経由も `human_intervention` で止まる。**CDP + Playwright**（`scripts/gemini_review_cdp.py`）を使う。v4 レビューと v5 改善（中央帯の削除、吹き出しの簡素化、冒頭字幕の核心提示）の実測は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「夕焼けShort v5」節。

**AIレビューは厳しめに**（2026-11-26 オーナー指示）。「公開可」をそのまま受け取らず、低重大度の指摘も原文・実フレームで照合し、根拠を超えた表現を actively 探す。さらに **冒頭の結論カード（ドデカ結論フリップ）と、締めの定型挨拶「寄り道ラボ、また寄り道、続けます」が無いことも必須確認項目** にする。依頼文にこの2点を明示して聞くこと。詳細は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「AIレビューは厳しめに」節。

既存ShortをFreeVideo背景に作り直すときの実測（古い spec の `vid` 差し替え、同じID差し替え不可、根拠テーブル、Studio の AI 設定）は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「既存ShortをFreeVideo背景に作り直す」節。夕焼けShortの7シーン分の背景生成と、clip5 の電柱・電線を構図変更で直した実測は同文書の「夕焼けShortのFreeVideo背景」節、対応表は `data/solo_sunset_art_map.json`。

エージェントチームの役割分担・受け渡し・ゲートは [`AGENT_TEAM.md`](AGENT_TEAM.md)。Shorts 制作を複数エージェントで進めるときは、担当を起動する前にまずこの定義を読む。動画に触れる担当は各自で `VIDEO_CREATION_PRECHECK.md` と `SOLO_SHORT_PROCEDURE.md` を読む必要がある。

夕焼けShortの成果物判定（`_fv` が元ファイルと SHA256 完全一致した実測）、修正台本を上書きせず別 slug で再描画する手順、kana・字幕・末尾3カードの確認結果は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「夕焼けShortの成果物判定と修正台本の再描画」節。`make_short2.main()` は slug から出力名を決めるので、**slug を変えないと既存 mp4 を上書きする**。

夕焼けShort v3（冒頭結論カードと締め挨拶の削除）と v4（末尾の「チャンネル登録」誘導の削除）の手順・実測は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の同名節。共通パッケージ `E:\yt-shorts-kit\ytcore\make_short2.py` の CTA をプロセス内だけで差し替える方法を記録している。**現行の成果物は `out/short_solo_sunset_v4.mp4`**。

夕焼けShort v3（冒頭結論カードを `hook_card=false` で削除、締めの定型挨拶を削除）の作り方・代表フレーム確認・描画前提ファイルの復元は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「夕焼けShort v3：冒頭結論カードの削除と締め挨拶の削除」節。新規スクリプトは `scripts/gen_solo_sunset_v3.py` と `scripts/build_solo_sunset_v3.py`。

夕焼けShort v4（末尾の登録誘導を削除）の作り方は同文書の「夕焼けShort v4：登録誘導の削除」節。**ytcore の実体は `E:\yt-shorts-kit\ytcore`（`__editable__.yt_shorts_kit-0.2.0.pth` 経由）で、`E:\ytcore` ではない**。共通パッケージの `make_short2.main()` が `nolong` の末尾ナレーションに CTA を足すため、v4 は `scripts/gen_solo_sunset_v4.py` と `scripts/build_solo_sunset_v4.py` の中だけで spec と `draw_scene` を上書きしている。

夕焼けShort v8（上部3列吹き出しをAI生成プレゼン画像2枚へ置換）の作り方・`inspect.getsource → exec` による `draw_scene` のプロセス内差し替え・768x1376→1080x1920 の cover で上下15pxを切る実測・確認範囲は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「夕焼けShort v8」節。共通パッケージ `E:\yt-shorts-kit\ytcore\make_short2.py` は書き換えず、slug は `solo_sunset_v8`。採用画像と却下理由は `docs/research/20261127_sunset_diagram_review.md`。

夕焼けShort v9（v8 へ魔王魂「ピアノ41」のBGMを追加）の曲選定理由・**spec の `bgm` 曲名だけではファイルが選ばれず `channel.toml` の既定 piano12 が鳴る落とし穴**・プロセス内での `BGM['file']`/`BGM['credit']` 差し替え・BGM混入の相関による証明（ナレーション後の無音窓で v9 と音源の相関 0.947）は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「夕焼けShort v9」節。slug は `solo_sunset_v9`。

新規動画のテーマ提案・着手前は、台帳（`data/youtube_ids.json`）に加えて `docs/` 全体（SHORTS_PRODUCTION_NOTES / research / themes）を grep して既出を確認すること（2026-11-23 にオーナー指示。「1円玉」が制作済みだった見落としによる）。

視聴傾向とコメント（10件以上）からの関心トピック分析は [`research/20261126_audience_topics_from_ask_studio.md`](research/20261126_audience_topics_from_ask_studio.md)。3分類（経済・時事／歴史の通説のウラ／自然科学・天文の検証）と、議論が活性化する結びの投げかけを記録している。新規題材の選定と台本の結び方に使う。
2026-11-28 に Ask Studio へ9質問して戦略を組み立てた。質問と返答の要点は [`research/20261128_ask_studio_interview.md`](research/20261128_ask_studio_interview.md)、現行方針は [`CHANNEL_STRATEGY_20261128.md`](CHANNEL_STRATEGY_20261128.md)。Ask Studio の回答は AI 生成なので、数字・因果関係は Studio 画面か一次資料で照合するまで確定値にしない。
2026-11-30 に Ask Studio へ「今週の優先3つ／やめること1つ／KPI」を質問した。回答と自プロジェクトでの採用・保留の判断は [`research/20261130_ask_studio_strategy.md`](research/20261130_ask_studio_strategy.md)。AI回答の数値は未照合。1日2〜3本化と尺・長尺時間の変更はオーナー判断待ちで反映していない。
戦略の制作への反映先: [`VIDEO_CREATION_PRECHECK.md`](VIDEO_CREATION_PRECHECK.md) の「2026-11-28 追記」、`SOLO_SHORT_PROCEDURE.md` の1章、`SHORTS_PRODUCTION_NOTES.md` の同名追記、`shorts-standard/README.md` / `CHANGELOG.md` v1.1.1。共通ルールは0秒の画面上結論カード禁止・末尾定型文カット・「確かめる」型優先。**`shorts-standard/` の30〜45秒固定は変更していない**（50〜60秒化はオーナー判断待ち）。
同ジャンルで伸びているショーツの実数調査は [`research/20261128_rising_shorts_same_genre.md`](research/20261128_rising_shorts_same_genre.md)。YouTube Data API の再生数と yt-dlp の冒頭字幕から、伸びた動画の0秒は「結論カード」ではなく行為・会話・具体日付だったと記録している。採用ルールと実験に分けてあり、`shorts-standard/` の30〜45秒固定は変更しない。
競合調査から使えるものは制作ルールへすべて反映済み（`VIDEO_CREATION_PRECHECK.md` の追記、`SOLO_SHORT_PROCEDURE.md` 1章、`SHORTS_PRODUCTION_NOTES.md` の追記）。必須化したのは固有名詞＋具体数字のタイトル、0秒から動く実写／図、今月の天文イベント、大河ドラマ連動の題材。史料引用文だけの0秒・誤解→「実は」・22〜32秒は別slugの実験候補で、結果までルール化しない。競合素材のコピー・権利未確認クリップの使用は禁止。
ユーザーから渡された Shorts リサーチャー兼構成作家の依頼文は「保存済み」と記録していたが、**`research/20261128_shorts_researcher_prompt.md` はリポジトリに存在しない**（2026-12-09 に全ブランチを確認）。波括弧は例示なので、実行時は寄り道ラボの実データへ置き換え、既出チェックと事実／仮説の分離を守る。23:55 の scheduled task 用の完全仕様とされる `research/20261128_shorts_research_spec.md` も**存在しない**。

**毎日23:30の競合ショーツ調査は [`research/20261127_shorts_competitor_survey.md`](research/20261127_shorts_competitor_survey.md)。** 自チャンネル（寄り道ラボ、約60人）より登録者が多く同ジャンルのショーツ上位チャンネルを調べ、冒頭フック・タイトル型・投稿頻度の戦略を記録している。定期タスク ID `schedule-be0b2a9d-f455-4827-b47a-107dfc53ccd0`。`docs/KNOWHOW.md` が参照する5つの戦略文書が未存在（参照切れ）もここに明記した。

**ショーツの成否は長尺のCTRではなく「視聴を継続（Stayed to watch）率」で測る**（2026-11-27 オーナー指示）。直近5本の実測は継続率14.55〜22.62%、平均約19.5%、平均視聴時間は多くが25秒前後。約8割が冒頭で離脱している。戦略は「冒頭1〜2秒で結論を出す」「タイトルは疑問形＋結論の先出し」「25〜30秒時点で図を切り替える」に更新済み。ループ再生で平均視聴時間4分50秒になった「冬に息が白くなる」は例外扱い。詳細は同レポートの「自チャンネルの直近ショーツ実績」節。

**この決定は制作フローの3つの入口に反映済み**（2026-11-27）。台本を作る担当は [`shorts-standard/PROMPT.md`](../shorts-standard/PROMPT.md) 項目2・3、すべての動画制作担当は [`VIDEO_CREATION_PRECHECK.md`](VIDEO_CREATION_PRECHECK.md) の「Shorts の成否指標」、実測ノウハウは [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の同名節を読む。**冒頭の結論カード（ドデカフリップ）は画像として禁止（`hook_card=false` 維持）だが、ナレーション／字幕の言葉で問い＋結論を先出しするのは今回の実測に基づく新ルール**。両者は別の指示で両立する（根拠: `scripts/make_short2.py` L119-122）。`tests/test_shorts_standard.py` は22件すべて通った。

**「冒頭に人の姿を出すと継続率が上がるか」は検証待ちの仮説**（2026-11-27 オーナーの気づき）。ショーツにはサムネイルが無いので、冒頭1〜2秒の映像に人物を出すかどうかをテスト変数として扱う。**まだ制作ルールには入っていない**。実測で確認できてから反映する。詳細は [`research/20261127_shorts_competitor_survey.md`](research/20261127_shorts_competitor_survey.md) の「検証待ちの仮説」節。

2026-11-29 に背景ルールを更新: **背景にはAI生成の動画または画像のみを使い、1本の動画内で同じ背景は使い回さない**。地図・一次資料・自作の図は前景の資料として扱い、背景には使わない（[`VIDEO_CREATION_PRECHECK.md`](VIDEO_CREATION_PRECHECK.md) の 2026-11-29 節）。2026-11-23 の「背景映像は FreeVideo のAI映像」はこのルールに吸収された。
画像生成の道具は 2026-12-02 に再確認: FreeVideo のテンプレート「**Z-Image-Turbo Int8: テキストから画像へ**」で背景の静止画を作れる（モデル 11.33 GB の初回配置が必要）。モデル URL と配置先、GUI の操作手順は [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) の「FreeVideo の『テキストから画像へ』で背景画像を作る」節。
h3-ncnn-vulkan（nihui版）の導入は別担当へ移行。公式仕様調査と実機事前チェックの引き継ぎ文書（`research/20261129_h3_handoff.md`）は**リポジトリに存在しない**。T2VAで約128GB必要なため C: では不足し、E: を推奨する記録がある。このセッションではインストール・生成は未実施。

味覚マップ制作の振り返りは [`research/20261123_tongue_taste_map_retro.md`](research/20261123_tongue_taste_map_retro.md)。ルールファイルの古さ、予約枠の重複、カタカナ字幕と発音辞書の両立、動画添付の別ポート回避などを記録している。公開後の比較記録の準備は [`research/20261123_tongue_taste_map_followup.md`](research/20261123_tongue_taste_map_followup.md)。

**チャンネル全体の運営方針は [`CHANNEL_STRATEGY_20261128.md`](CHANNEL_STRATEGY_20261128.md)。** 収益化の2段階、長尺とShortの役割分担、投稿枠の提案、4週間の実験と撤退条件をまとめてある。旧 `CHANNEL_STRATEGY_20261124.md` は存在しない（参照切れ）。個々の制作手順より上位の方針なので、題材や投稿ペースを変える前に必ず読む。

**ニッチの決定と100本の題材候補は [`NICHE_AND_100_IDEAS_20261124.md`](NICHE_AND_100_IDEAS_20261124.md)。** サジェストAPIの実測（`data/suggestion_20261124.json`）で需要を確かめ、全384本との既出照合を済ませた100本を採点順に並べてある。新しい題材を出す前に、まずこの表に無いかを確認する（重複した3本は差し替え済み）。

**アルゴリズム指標ごとの成長戦略は [`YOUTUBE_ALGORITHM_GROWTH_STRATEGY.md`](YOUTUBE_ALGORITHM_GROWTH_STRATEGY.md)。** インプレッション、動画別CTR、スワイプ率、視聴時間、リピーター、検索流入、関連動画の導線を実測値つきで整理し、テスト方法と週次計測を設計してある。動画別CTR、トラフィックソース、視聴者属性、リピーター回数は未取得と明記している。**Shortの台本設計の型は [`YOUTUBE_GROWTH_SYSTEM.md`](YOUTUBE_GROWTH_SYSTEM.md)**（CTR・維持率を設計するフック／タイトル／サムネイル／構成／CTAのルール）。**AI活用の制作ワークフローは [`AI_PRODUCTION_WORKFLOW.md`](AI_PRODUCTION_WORKFLOW.md)**（工程ごとの道具・テンプレート・公開前チェックリスト・人が残す場所）。**収益化システム一式は [`MONETIZATION_SYSTEM.md`](MONETIZATION_SYSTEM.md)**（YPP申請準備、AdSense、各収入源の導入時期、権利の未確認、リスク）。**パフォーマンス分析システムは [`ANALYTICS_SYSTEM.md`](ANALYTICS_SYSTEM.md)**（指標ごとの取得状況、成功パターンの実測、低パフォーマンスの切り分け、週次・月次レビュー、未取得のTo Do）。題材や投稿ペースを変える前に、まず運営方針とこの5つを読む。

## 1. 動画を作るときに読む順番

| 順 | 文書 | 内容 |
| --- | --- | --- |
| 1 | [`VIDEO_CREATION_PRECHECK.md`](VIDEO_CREATION_PRECHECK.md) | 制作前の必須確認（工程・根拠と演出の分離・未確認を完了扱いしない） |
| 2 | [`SHORTS_STANDARD_INTEGRATION.md`](SHORTS_STANDARD_INTEGRATION.md) | Shorts 制作標準の使い方・既存パイプラインとの差分・検査の階層 |
| 3 | [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) | **実測ノウハウ本体**（画面の安全領域、資料画像、AI生成、投稿、失敗と対処） |
| 4 | [`VIDEO_PRODUCTION_RUNBOOK.md`](VIDEO_PRODUCTION_RUNBOOK.md) | 長尺の手順（VOICEVOX・描画・公開・トラブル対処） |
| 5 | [`MAIN_TEXT_ONLY_WORKFLOW.md`](MAIN_TEXT_ONLY_WORKFLOW.md) | リモートへ素材を上げない運用（push の作法） |

## 2. ツール（スクリプト）と役割

| スクリプト | 役割 | 実測 |
| --- | --- | --- |
| `scripts/shorts_standard.py` | 標準 JSON の検査（`validate.py` 実行＋追加規則）とレンダラ spec への変換 | 2026-11-04 |
| `scripts/gen_image_cdp.py` | **ChatGPT の画像生成**（Chrome を CDP で操作、blob 画像を canvas 経由で取得） | 2026-11-05 |
| `scripts/studio_cdp.py` | **Studio の公開設定・字幕**（Playwright、チャンネルID検証つき） | 2026-11-05 |
| `scripts/chatgpt_image.py` | bsk 経由の画像生成（**不安定・非推奨**。CDP 版を使う） | 2026-11-05 |
| `scripts/make_short2.py` | 縦型 Short の描画（1080x1920、VOICEVOX、FFmpeg） | 既存 |
| `scripts/pack_short.py` | 投稿パック作成（`--tags=` で単独 Shorts も可） | 2026-11-04 |
| `scripts/main_push_textonly.py` | 素材を含めずに main を更新（`--path` で範囲限定） | 2026-11-04 |
| `scripts/install_git_hooks.py` | pre-push（素材の push 防止）/ pre-commit（Shorts 検査） | 2026-11-04 |
| `scripts/cleanup_posted_media.py` | 投稿済み動画のローカルコピーと中間生成物の整理（既定dry-run、`--apply`で削除）。`cleanup_uploaded.py`（台帳キーのみ）より範囲が広く、題名照合で台帳未記載の投稿済みも拾う | 2026-12-03 |

## 3. これだけは覚えておく（要点）

### 制作
- Shorts は **brief → result.json → check → to-spec → 描画**。`needs_review` のままでは `to-spec` が通らない
- 日々の Short（solo／ペア共通）は `data/short_*.json` に `claims[]` / `needs_research[]` と各シーンの `scenes[].claim_ids` を書き、`python scripts/check_short_evidence.py <spec>` を通す。**`end: true` のエンドカードは対象外とし、それ以外のシーンの `claim_ids` を検査する**。答えを変えない未確認は理由を添えて `needs_research` に残す（[`SHORT_EVIDENCE_GATE_20261120.md`](SHORT_EVIDENCE_GATE_20261120.md)）。
- **`python` は Windows Store のスタブでゲートが実行できない**（2026-11-26、夕焼けShortで実測）。`python scripts/check_short_evidence.py ...` は `[exit code: 1]` で stderr に `Python` だけ出る。`C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe` を明示すると実行でき、出力は文字化けするが終了コードと「OK／ERROR」は読める。
- 素の `pytest` は `pytest.ini` の `testpaths = tests` により `tests/` のみを収集する。`out/` と `tools/` は生成物・同梱ツールのテストを拾わないための除外（2026-12-01 実測）。
- 画面の安全領域: タイトル y≈200（**全角18文字まで**）／大テロップ y≈520／字幕 1470–1540／注記は 1556 以降
- 背景は **シーンごとに変える**（`art_map.json`）。同じ絵が続くと単調
- 明るい画像の上に字幕を置くときは、**下半分に暗幕**を入れる（入れないと読めない）
- 描画は repo 内の `scripts/make_short2.py` で足りる。`scenes[].vid`（動画背景）と `spec['bgm']` の曲名指定（`channel.toml` の `[bgm] dir`+`pattern` で引く）に対応済み（2026-12-02）

### 根拠
- claims は `source_type: primary`（一次資料URL必須）か `ai_assistant`（AI回答可・WARN が出る）
- 数字・固有名詞・因果関係は可能なら一次資料で裏取り。誤りが判明したら概要欄で訂正

### ブラウザ自動化（重要）
- **Studio と画像生成は CDP + Playwright を使う**（bsk はクリックが弾かれ、ラベルが文字化けする）
- Chrome は `--remote-debugging-port=9222 --user-data-dir=C:\Users\neoen\.chrome-automation` で起動
- 未ログイン・チャンネル違いを検知したら**止まる**（無限リトライしない）
- ChatGPT の生成画像は `blob:` URL。**ページ内 canvas → toDataURL** で取り出す
- Studio の公開設定は `ytcp-icon-button#select-button`（同じ id が4つあるので限定する）

### 公開
- API は**常に private** でアップロード。公開は Studio（または `studio_cdp.py publish`）
- **予約済み（`private` + `publishAt`）の公開日時は後から API で変えられる**。`python scripts/yt_api.py schedule <video_id> "YYYY-MM-DD HH:MM"`（日本時間）→ `videos.list(part='status')` で読み直して確認。Studio の日時ピッカー自動操作は `完了` が disabled で詰まりやすいので使わない（2026-12-09 実測）
- 公開判定は `https://www.youtube.com/oembed?url=...&format=json` が **200/403** で確認できる
- API クォータは**残量で落ち方が変わる**（captions 400 units が落ちても videos.update 50 units は通ることがある）
- 1日のクォータ回復は太平洋時間の深夜（日本時間の夕方ごろ）

### 投稿済み判定とディレクトリ整理（2026-12-03）
- 台帳 `data/youtube_ids.json` に無い動画でも投稿済みのものが多数あった（baby系・fj系・tiktok系など）。**題名照合**で判定: `cache/_channel_videos.json`（チャンネルの全アップロード題名。無ければ `cleanup_posted_media.py` が YouTube API で再取得）と `upload/<key>/title.txt`・`data/short_*.json` の title を正規化して比較する。
- `cleanup_uploaded.py` は台帳キーの完全一致だけなので取りこぼす。`cleanup_posted_media.py` は題名一致も見るが、**short_/tiktok_ 系は同名の長尺が投稿済みでも別動画**なので topic 名ではなく題名一致を必須にしている。
- 2026-12-03 の実施で out 3.2GB→246MB、upload 707MB→298MB、cache 1.5GB→542MB、assets 2.3GB→1.8GB（計約5.2GB削減）。削除記録は `E:/rekishikaisetu/sigcmp_view/cleanup_posted_20261203.txt`。git管理下の prompts.json/manifest.json は復元済み。
- 残したもの: `short_giin_teisu_31`/`short_bonus_heikin_2026`/`short_buffett_96`（未アップロード確定）、`toji_cold`/`wsts_semiconductor_18t`/`keigo_sasete`/`shinkansen_delay`（制作中）、題名不一致で未確認のもの（geminids2026、nenga、news_tohoku、earliest_sunrise、tsunami_surge、typhoon_eye、jt_russia、ginza各版、tiktok未確認5本など）。

### 記録
- 失敗したら「症状 → 原因 → 対処」を [`SHORTS_PRODUCTION_NOTES.md`](SHORTS_PRODUCTION_NOTES.md) に追記する
- 再現できる粒度で書く（URL形式、切り出し比率、セレクタ、コマンド）

## 4. 直近の実例（時系列）

| 日付 | 題材 | 学んだこと |
| --- | --- | --- |
| 2026-11-04 | `edo_map_date`（江戸図の年代） | NDL の IIIF 画像利用、資料の切り出し、タイトル文字数、`long_id` 任意化 |
| 2026-11-05 | `shodo_heritage`（書道の無形文化遺産） | ニュース題材、AI生成背景、日付表示、CDP での画像取得と Studio 操作 |

## 5. 未対応・残課題

- 画像は API（`OPENAI_API_KEY`）にできれば最も安定（ブラウザは UI 変更に弱い）
- 既存の `data/short_*.json`（旧形式）の標準形式への移行：`scripts/migrate_short_to_standard.py` で機械移行（status=needs_review、claims は空、needs_research に未確認項目を列挙）。人が出典を照合して claims を埋め status=ready に上げてから to-spec で変換する。
- 長尺と Shorts の自動ペアリング（現在は手動）
冬の入浴事故Short（2026-12-06）の一次資料・Windows環境の詰まり（fv_clips のPATH、ffprobe、ASR/レビューのPython、end_summary）と未確認範囲は SHORTS_PRODUCTION_NOTES.md の同名節。
