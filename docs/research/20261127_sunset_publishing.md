# 夕焼けShort v10 の公開準備（2026-11-27、shipper）

team task-23。対象は [`out/short_solo_sunset_v10.mp4`](../../out/short_solo_sunset_v10.mp4)（43.67秒 / 6,190,345バイト / 1080x1920 / 30fps / H.264 + AAC）。オーナー指示は「公開準備させて」のみで、**実際の公開・予約の確定はしていない**。投稿可の最終判断もしていない（ユーザーが BGM を聴いて承認するまで公開しない）。

## 事前確認

- ルート `AGENTS.md` 全文、`docs/VIDEO_CREATION_PRECHECK.md` 全文、`docs/KNOWHOW.md`、`docs/SOLO_SHORT_PROCEDURE.md` 全文、`out/short_solo_sunset_v10_description.md`、`docs/research/20261127_sunset_v10_video_review.md` を読み、`scripts/read_procedure.py` で手順書の全4部分を表示し、確認問題15問に全問正解して自分名義の印を作った（`PROCEDURE_ACK_SKIP` 不使用、印は24時間有効）。
- `docs/CHANNEL_STRATEGY_20261124.md` は実在しない。`docs/KNOWHOW.md` L41 と `docs/research/20261127_shorts_competitor_survey.md` L85 で「参照切れ」と明記済み。投稿枠の方針は KNOWHOW.md の要約（Short は火金20:00／木土12:00）を採用した。原本が見つかり次第合わせる必要がある。
- 作業開始前とアップロード直前に `data/youtube_ids.json` を走査し、`short_solo_sunset_v10` および `sunset`／`夕焼け` を含むキーが **0件**（全249件）であることを確認した。二重投稿なし。

## アップロード結果

- 投稿パックを `upload/short_solo_sunset_v10/` に作成（動画・字幕・`title.txt`・`description.txt`・`tags.txt`）。概要欄は [`out/short_solo_sunset_v10_description.md`](../../out/short_solo_sunset_v10_description.md) をそのまま使用。
- 実行（KNOWHOW.md の実測どおり）:
  ```powershell
  $env:PYTHONUTF8=1
  $env:PYTHONPATH='C:/Users/neoen/AppData/Local/Programs/Python/Python311/Lib/site-packages'
  & 'C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe' scripts/yt_api.py upload short_solo_sunset_v10
  ```
- 回線の一時エラー（SSLEOFError / gaierror / ServerNotFoundError）で最大7回リトライしたが、resumable upload が再開して完了。**video_id: `rKX5zxUhG-Y`**、`privacy=private`、`captions ok`。
- `yt_api.py` が台帳へ自動記録（`short_solo_sunset_v10` / `video_id=rKX5zxUhG-Y` / `privacy=private` / `via=api`）。手動での二重記入はしていない。

## API で確認した設定

`videos().list(part='snippet,status', id='rKX5zxUhG-Y')` の読み戻し:

- `privacyStatus`: **private**、`uploadStatus`: processed、`publishAt`: なし（予約未設定）、`madeForKids` / `selfDeclaredMadeForKids`: false
- タイトル: `夕焼けは、なぜ赤いのか？ 空が青いのと同じ仕組み #Shorts`
- タグ8件: 夕焼け / 夕日 / 空が青い理由 / 散乱 / 気象庁 / 雑学 / 検証 / Shorts
- 概要欄: `out/short_solo_sunset_v10_description.md` の全文と一致。**内部メモ・レビューの採否・「動画では使っていないこと」は入っていない**。視聴者向けの出典・クレジット・「AI生成の模式図」「背景映像は FreeVideo(MiniMax H3)によるAI生成で、イメージです」「音声：VOICEVOX:四国めたん」「音楽：魔王魂 ピアノ12」を確認。
- `containsSyntheticMedia=True` を `videos().update(part='status')` で設定（AI映像＋AI生成図のため）。`publishAt` は渡さず、予約を付けていない。**API の読み戻しには `containsSyntheticMedia` が出ない**（既知の挙動。KNOWHOW.md 参照）。

## 予約枠の実測と候補

- `scripts/check_slots.py` は現在の作業ツリーに無かったため、git 履歴のコミット `9839e05` から復元して使用（API 読み取りのみ、書き込みなし）。
- `python scripts/check_slots.py --days 21` および `--days 45` の結果: 台帳250本 / API取得247本 / 不在3本（`short_islands`・`short_lightning`・`short_moon`）。予約は +45日窓で以下の4件のみ、**同時刻の重複なし（終了コード0）**。

  | JST | キー |
  | --- | --- |
  | 2026-12-15 12:00 | short_solo_galileo_sore_nl |
  | 2026-12-16 12:00 | short_solo_brain_origin_nl |
  | 2026-12-17 12:00 | short_solo_columbus_flat_nl |
  | 2026-12-19 12:00 | short_solo_bukka_katei_nl |

- 台帳の `publishAt` は実態より古いため正としていない。API 実測を正とした。
- **候補枠（確定はユーザー判断に委ねる。今回は予約していない）**: 原則枠のうち直近で空いている **2026-11-28（土）12:00** と **2026-12-01（火）20:00**。いずれも +45日窓の既存予約と重複しない。日別本数は4件と少ないが、BGM の実聴承認が先。

## 未確認・保留

- **Studio の「AIの使用＝はい」目視確認は未完了**。原因は切り分け済みで、CDP 9222 のブラウザは **別チャンネル `UCBQ8nx5q0_P9NrtStUkSTEg`（暮らしの判断メモ）** でログインしており、寄り道ラボ（`UCN_do9fcssctmkrNsRWOO9A`）ではない。このため `/video/rKX5zxUhG-Y/edit` は「エラーが発生しました。」、寄り道ラボの `/videos` は「このページを表示する権限がありません」を返した。Playwright の `connect_over_cdp` は180秒でタイムアウトし、raw CDP ではラジオも「AI」の文字も DOM に出なかった。KNOWHOW.md L835 にも「2026-11-22 のUIでは AI 開示ラジオが見つからず、radio 確認は未実施」の記録がある。**チャンネル違いを検知したら止まる**という手順（KNOWHOW.md / SOLO_SHORT_PROCEDURE.md）に従い、アカウント切り替え・ログイン操作はしていない。API で `containsSyntheticMedia=True` を設定済みだが、**Studio 側で「はい」が目視できたとは書かない**。ユーザーが寄り道ラボで CDP ブラウザをログインし直せば確認可能。
- BGM（魔王魂 ピアノ12）の実聴バランスは未確認。レビューで数値（-14.3 LUFS / -1.5 dBTP、音源との相関 0.607）は確認済みだが、聴感はオーナーが聴いて承認するまで保留。**投稿可の判断はしない**。
- 連続再生、ナレーション全編の実聴、字幕同期の実聴、スマホ実機での可読性と UI 被りは、レビュー資料 [`20261127_sunset_v10_video_review.md`](20261127_sunset_v10_video_review.md) のとおり未確認。
- X の紹介投稿予約は未実施（公開時刻が未確定のため）。

## 公開予約の確定（team task-24、2026-11-27、shipper2）

オーナーが BGM の実聴を承認し、残りを委任されたため、予約を1回だけ実行した。作業開始前にルート `AGENTS.md`、`VIDEO_CREATION_PRECHECK.md`、`KNOWHOW.md`（公開・予約・X予約の節）、`SOLO_SHORT_PROCEDURE.md` 全文、`scripts/read_procedure.py` の全4部分と確認問題15問を自分で進め、自分名義の印を作った（`PROCEDURE_ACK_SKIP` 不使用、`SOLO_SHORT_QUIZ.md` の変更なし）。

### 実行内容

- lead が `scripts/check_slots.py --days 7` で +7日窓に予約ゼロ・重複なしを再確認済み。指定どおり 2026-11-28（土）12:00 JST に予約した。
- `scripts/yt_api.py` の認証は寄り道ラボ（`UCN_do9fcssctmkrNsRWOO9A`）を `whoami` で確認。既存 status は `privacy=private` / `publishAt` なし（予約前）だった。
- `videos().update(part='status')` を1回だけ実行。`publishAt='2026-11-28T12:00:00+09:00'` を指定し、既存の `containsSyntheticMedia=True` を上書きで消さないよう body にも明示した（API の `list(part='status')` 読み戻しにはこの項目が出ないため、`cur.get()` を使う `cmd_schedule()` では誤って false になる問題を回避）。
- 更新レスポンス: `privacyStatus=private` / `publishAt=2026-11-28T03:00:00Z` / `containsSyntheticMedia=true`。
- `videos().list(part='status')` で読み戻し確認: **`privacyStatus=private`**、**`publishAt=2026-11-28T03:00:00Z`**（= 12:00 JST）。予約は指定時刻の1回のみで、変更・再予約なし。
- 台帳 `data/youtube_ids.json` の `short_solo_sunset_v10` に `publishAt: "2026-11-28T03:00:00Z"` を `yt_api.save_ids_atomic()` で追記（既存値は上書きしていない）。

### X 予約

- **未実施**。CDP 9223 はリスナーが無く（127.0.0.1:9223 接続拒否、`Get-NetTCPConnection` でも 9222 のみ）、`scripts/x_schedule.py` のソースも現作業ツリーに存在しない（古い `.pyc` のみ）。手順どおり無限リトライせず、ログイン切替もしていない。9222 は別チャンネル（暮らしの判断メモ）なので操作していない。
- やるなら、9223 を起動してログイン済みブラウザを用意し、`scripts/x_schedule.py rKX5zxUhG-Y "2026-11-28 12:05"` を1回実行し、予約一覧で `shorts/rKX5zxUhG-Y` の重複が無いことを確認する。

### 未確認・注意（前節から継続）

- **Studio の「AIの使用＝はい」目視確認は未完了のまま**。CDP 9222 が別チャンネルなのでチャンネル違いで停止し、アカウント切替はしていない。API で `containsSyntheticMedia=True` を設定・維持したことをもって対応とし、目視で「はい」を確認したとは書かない。
- 連続再生、全編の実聴、字幕同期の実聴、スマホ実機での可読性は未確認（前節のとおり）。オーナーが BGM を承認済みだが、それ以外の未確認範囲を完了扱いにはしない。
- 予約時刻が来たら `scripts/check_published.py short_solo_sunset_v10` で公開されたかを確認する（まだ実行していない）。
