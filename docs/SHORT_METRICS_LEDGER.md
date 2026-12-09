# Short 計測台帳（`data/short_ledger.csv`）

E1改（尺）・E3改（検索語）・E4新（冒頭数字）の判定を、月曜と日曜の**10分**で終えるための台帳。API で取れる列は自動、Studio 画面でしか取れない列だけ手入力する。

## 更新手順（1日1回、10分）

```powershell
.venv\Scripts\python.exe scripts/yt_api.py stats --csv data/short_ledger.csv   # 台帳を更新
.venv\Scripts\python.exe scripts/yt_api.py due48                              # 48時間値を入れる対象を表示
```

- 全動画（公開・非公開・予約）の `slug` / `video_id` / `published_jst` / `privacy` / `duration_sec` / `views` / `likes` / `title` / `measured_at` を上書きする。
- 手入力列 `retention_48h` / `avg_view_48h` / `headline_num` / `note` は `video_id` で引き継ぐ（2026-12-09 に引き継ぎを実測確認済み）。
- API クォータは約 250 ユニット（242本を50件ずつ）。1日1回なら無料枠（10,000/日）内。
- CSV は UTF-8 BOM 付きなので Excel でそのまま開ける。
- `measured_at` は「その行の数値が最後に変わった時刻」。変化が無い行は前回の値を保つので、連続実行しても git の差分は増えない。
- アップロード プレイリストは**同じ動画を重複して返すことがある**（2026-12-09 は 417行中87本が重複）。`stats` は `video_id` で重複を除いてから書く。

## 列の意味

| 列 | 取得元 | 内容 |
|---|---|---|
| `slug` | `data/youtube_ids.json` | 台帳キー。無い動画（手動アップロード・重複）は空 |
| `published_jst` | API | 公開予約日時。予約前は `publishAt`、公開後はその時刻 |
| `privacy` | API | **現在の**公開状態。`youtube_ids.json` の `privacy`（アップロード時点の記録）とは別物。`private` でも `published_jst` が未来なら「予約済み」 |
| `duration_sec` | API | 尺（秒）。`PT1M7S` を秒に変換 |
| `views` / `likes` | API | 取得時点の累計 |
| `retention_48h` | **手入力** | 公開48時間時点の「視聴を継続」（%）。Studio の各動画アナリティクス |
| `avg_view_48h` | **手入力** | 同じ時点の平均視聴率（%） |
| `headline_num` | **手入力** | 冒頭0〜3秒の結論に具体数字が入っているか（yes / no / unknown） |
| `note` | **手入力** | 出典ラベル（画面確認 / Ask Studio / 未照合） |
| `measured_at` | 自動 | この行の数値を取った時刻 |

継続率と平均視聴率は Data API では取れない（Analytics API の権限が無い）。Studio 画面から手で入れる。

## 流入元はどこで見るか（2026-12-09 に確定）

**使うのは詳細モードの「トラフィック ソース」表だけ。** 手順は Studio → チャンネルの分析情報 → 詳細モード → 内訳「トラフィック ソース」。URL は `dimension=TRAFFIC_SOURCE_TYPE`。

2026-12-09 の実測（過去28日 = 2026/11/10〜12/07、視聴回数）:

| トラフィック ソース | 視聴回数 | 割合 |
|---|---|---|
| ショート フィード | 40,213 | 93.8% |
| YouTube 検索 | 1,813 | 4.2% |
| その他の YouTube 機能 | 304 | 0.7% |
| 直接入力または不明 | 254 | 0.6% |
| チャンネル ページ | 108 | 0.3% |
| ブラウジング機能 | 96 | 0.2% |
| 外部 | 69 | 0.2% |
| 関連動画 | 19 | 0.0% |
| 通知 / 再生リスト / 音声のページ | 11 / 8 / 1 | 0.0% |
| **合計** | **42,896** | 100% |

- 概要タブのカード（検索54% / チャンネルページ13% / 関連動画11%）は**この表と同じ指標ではない**。検索は 1,813回 = 4.2% で、54% なら 23,164回になる。カードの分母の定義は未確定なので、**判定に使わない**。
- **E3改（検索意図語）は「YouTube 検索の絶対数 ÷ 合計」で判定する。** 基準値は 4.2%（1,813 / 42,896）。

## 2026-12-09 09:00 時点の実測

- 242本（公開 165 / 非公開 77）。`video_id` の重複を除いた数。同一タイトルの重複は 14組。
- 非公開77本の内訳: 予約済み12 / 未公開のまま40 / 台帳に無い9 / 公開済みと同タイトルの旧版7 / superseded 5 / 公開後に非公開化4。詳細は [`PRIVATE_VIDEO_AUDIT_20261209.md`](PRIVATE_VIDEO_AUDIT_20261209.md)。
- 公開済みの尺: 30〜45秒 42本 / 46〜60秒 68本 / 61秒以上 53本（長尺を含む）。`shorts-standard/` の30〜45秒は**新規制作の基準**で、既存は50秒台が多い。
- 台帳に `publishAt` が無いのに実際は公開済みだった2本を修正した。
  - `short_jyoya_108`（除夜の鐘はなぜ108回？）: 2026-12-07 20:00 公開・272回
  - `shitsugyoritsu_2026_10`（完全失業率2.4%）: 2026-12-01 12:00 公開・126回
  - どちらも Ask Studio は「未公開」前提で公開順を提案していた。AI 回答をそのまま公開計画に使わない理由の実例。

## 判定のしかた（10分ルーティン）

1. `stats --csv` を実行し、`due48` で「記入待ち」を出す。
2. 記入待ちの動画を Studio で開き、`retention_48h` / `avg_view_48h` を入れる。`due48` は7日を過ぎたものを「取り逃し」として分ける（48時間値は後から取れない）。
3. `duration_sec` で 30〜35 / 40〜45 の2群に分け、`retention_48h` の平均差を見る（E1改）。
4. `title` の先頭15文字に固有名詞があるか、後半に検索意図語（高さ・理由・定義・2026）があるかで2群に分け、トラフィック ソース表の「YouTube 検索」絶対数と比べる（E3改）。
5. 結果は `data/studio_notes.md` に日付つきで追記する。

## 注意

- 数値は「取得時点」のスナップショット。あとから過去の48時間値を埋めることはできないので、48時間の前後で1回は実行する。
- 継続率の母集団は Studio の画面で確認する（動画単体か、チャンネル平均か）。

## 平均視聴率だけは API で埋められる（2026-12-09 追記）

- `scripts/yt_analytics.py`（再作成。スコープは `yt-analytics.readonly`）で `avg_view_48h` を機械取得できる。
  - 認可: `C:\Users\neoen\AppData\Local\Programs\Python\Python312\python.exe scripts/yt_analytics.py auth`（kaenozu@gmail.com）
  - 確認: `... whoami` / 1本: `... retention <video_id>` / まとめて: `... backfill --apply`
  - `backfill` は公開から50時間以上たっていて `avg_view_48h` が空の行だけを対象に、公開日〜翌日の `averageViewPercentage` を書く（dry-run が既定。`--apply` で保存）。
- **`retention_48h`（視聴を継続 / Stayed to watch）は Analytics API に存在しない。** Studio の画面（動画単体、または詳細モードの指標）でしか取れないので、この列は人が入れる。API で取れる `averageViewPercentage` をここに入れてはいけない（別の指標）。
- OAuth クライアントが「テスト」状態だと refresh token が **7日で失効**する（症状: `invalid_grant` / `RefreshError`）。再認証するか、Google Cloud の OAuth 同意画面を「本番環境」に公開して恒久化する。
