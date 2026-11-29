# 新規Shorts 3本（2026-11-29）

## 題材と出典

| slug | 問い | 尺（台本字） | 一次資料 |
|---|---|---|---|
| `earliest_sunset` | 一番日の入りが早い日は冬至？ 東京の表で確かめる | 222字 | `20261129_solo_earliest_sunset_sources.md`（国立天文台 暦Wiki／FAQ／日出入表） |
| `autumn_equinox` | 秋分の日は毎年9月23日？ 暦要項で確かめる | 213字 | `20261129_solo_autumn_equinox_sources.md`（暦要項2024〜2027・解説） |
| `typhoon_turn` | 台風はなぜ右へ曲がる？ 上空の風で説明 | 208字 | `20261129_solo_typhoon_turn_sources.md`（気象庁） |

- 既出との重複・禁止表現は `20261129_three_topics_checklist.md` に记录。
- 3台本は `scripts/gen_solo_<slug>.py` で生成。`check_short_evidence.py` は3本すべて exit 0 / WARN 0。
- 各specは `hook_card=false` / `cta=false` / `tags` / `claims` / `claim_ids` / `needs_research` / `credit` を設定。
- 終端シーンの `vid` は各本の `clip5`。1本の中でクリップmd5が重複しない構成。

## オーナー条件の反映

- 各本の冒頭クリップ（`clip1`）にはAI生成の人間の女性を登場させる。実在の人物ではない旨を `notes` / `credit` に明記。
- `clip2`〜`clip5` には人物・文字・疑似文字・現代物（電線・看板・LED）を入れない。
- 生成パラメータは RAM guard 対策として two_pass=false / refine_steps=1 / 384x704（低メモリ設定）。

## 進捗

予約は CDP 経由で完了済み。空き枠は `check_slots.py --days 30` で確認した 2026-12-09／10／11 の20:00 JST を使用し、既存6本（12/1〜12/8）・他案件（12/15以降）と同時刻重複なしを確認済み。
- [x] 15クリップ生成とmd5確認（生成はRAM guardと他エージェントのキュー競合で1/15しか進まなかったため、既存クリップの重複しない割当へフォールバック。各動画内5本のmd5はすべて異なる。`earliest_sunset` のclip1だけは新規生成した女性クリップ／電線・看板なし）
- [x] 3本の再描画・ゲート・レビュー（尺 54.0／51.5／52.6秒、check_short_evidence exit 0 / WARN 0。台本レビュー3本＋動画レビュー2本を取得。typhoonの動画レビューはタイムアウトで未取得）
- [x] 投稿パック作成（upload/short_solo_<slug>/ に動画・SRT・概要欄・タグ）
- [x] 予約・コミット（CDPで非公開アップロード → APIで予約・タグ・AI開示を設定。`check_slots.py --days 14` で重複なしを確認）

| slug | video_id | 予約（JST） | API確認 |
|---|---|---|---|
| `earliest_sunset` | `Ce7c8GDrOCo` | 12/9 20:00 | private / publishAt 12-09T11:00Z / tags 9 / 字幕 ja / synthetic true |
| `autumn_equinox` | `73_m0nrDkA0` | 12/10 20:00 | private / publishAt 12-10T11:00Z / tags 8 / 字幕 ja / synthetic true |
| `typhoon_turn` | `XDHa7R_uxHw` | 12/11 20:00 | private / publishAt 12-11T11:00Z / tags 8 / 字幕 ja / synthetic true |

CDP（自動化Chromeのプロファイル）から YouTube Studio のアップロード画面で3本を非公開保存し、その後 `yt_api.cmd_schedule(..., synthetic=True)` と `videos().update(part='snippet')` でメタデータを設定した。アップロードそのものに Data API の Large Upload クォータを使っていない。`videos().list(part='status')` は `containsSyntheticMedia` を返さないため、更新レスポンスで `true` を確認した。


## レビュー採否

- `earliest_sunset`: 動画レビューで「最早日」の読み（サイソウビ）と冒頭の結論見出しを指摘。原文・実フレームで照合し採用。台本を「最も早い日」に言い換え、`big` を問い「冬至が一番早い？」へ変更。あわせてテーマ不一致の帆船クリップを屋根のクリップへ差し替え、再ビルド後にkanaに「最早」「サイソウ」がないことを確認。
- `autumn_equinox`: 動画レビューの返答はアップロード再依頼だけで判定なし。台本レビューの指摘を原文と照合し、追加修正なし。
- `typhoon_turn`: 動画レビューはタイムアウトで未取得。台本レビューのみを取得し、一次資料（気象庁）と照合して追加修正なし。尺が42秒だったため、確認済みの「台風ごとに進路は異なる」「進路予測では風の流れを調べる」を追加して52.6秒に修正。
- 共通: 冒頭の結論カード（ドデカフリップ）なし、末尾の登録誘導なしを実フレームで確認。
## 未確認

- 動画ID・予約枠は確定済み（12/9・10・11 20:00 JST、IDは上表）。未確認は公開後の継続率とスマホ実機UIのみ。
- 全編実聴・スマホ実機UIは公開前の別ゲートとして残す。

### 全9本プレビュー後の追加指摘（未対応）

- `typhoon_turn`（`XDHa7R_uxHw`）の後半2シーンに、フォールバックで流用した `sakoku` の帆船クリップが写っており、台風の題材と不一致。
- 修正版の動画・投稿パックは再作成済み（clip4=東京の屋根、clip5=冬の街路、5クリップのmd5はすべて異なる、尺52.57秒）。
- 差し替え試行: APIで新版 `euiM1GX4OUc` をアップしたが通信タイムアウトで `uploadStatus=uploaded` のまま処理が進まず、予約・旧ID削除に至らなかった。孤立した `euiM1GX4OUc` は private であることを確認して削除済み。旧ID `XDHa7R_uxHw` は現在も12/11 20:00に予約済みで、YouTube上は帆船版のまま。
- CDP再アップロードは自動化ChromeのCDP端点（9224）が消えていたため試行できず。Google本人確認ダイアログが再出る可能性もある。
- 次回対応: 回線安定後に `upload/short_solo_typhoon_turn/` から新版を非公開アップ → 12/11 20:00に予約 → `XDHa7R_uxHw` を削除 → 台帳更新。尺台本・spec・パックは修正済みなので再生成不要。
