# クォータ回復後の実行手順（2026-11-29 時点）

## 状態

- 新規3本（`earliest_sunset` / `autumn_equinox` / `typhoon_turn`）は動画・投稿パック・spec・コミットまで完了。YouTubeへのアップ・予約は未実施。
- 既存6本（12/1〜12/8公開）の同一クリップ再利用を解消した新版も、差し替えアップが未実施。
- Google API のクォータは太平洋時間 0:00（冬季は日本時間 17:00）に回復する。データ API に残クォータを返すエンドポイントはない。

## 実行順序

| 実行時刻（JST） | コマンド | 必要ユニット（目安） |
|---|---|---|
| 2026-11-29 17:00以降 | `PYTHONUTF8=1 C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe cache/replace_six.py 1` | 約6,306 |
| 2026-11-30 17:00以降 | 同上 `cache/replace_six.py 2` | 約6,306 |
| 2026-12-01 17:00以降 | 同上 `cache/upload_three.py` | 約6,153 |

- `replace_six.py 1` = `sakoku` / `hinoeuma` / `cold_bath`（公開 12/1・12/2・12/3）
- `replace_six.py 2` = `winter_sunrise` / `edo_soba` / `mountain_extremes`（公開 12/4・12/5・12/8）
- `upload_three.py` = 新規3本（公開 12/9・12/10・12/11 20:00）

どのスクリプトも再実行安全:

- `replace_six.py` は台帳の `video_id` が想定旧IDと一致しなければスキップし、`superseded` に旧IDが残っていれば先に新IDの `publishAt` を回復してから旧IDを削除する。
- `upload_three.py` は台帳に動画IDがあれば再アップせず、予約が欠けていれば `cmd_schedule` で補完する。

## 実行後の確認

```bash
PYTHONUTF8=1 C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/check_slots.py --days 14
```

- 9本の予約（12/1〜12/11）がすべて `private` で `publishAt` を持つこと。
- 同時刻の重複がないこと。
- 旧IDが削除され、台帳の `deleted` に移動していること。
- `containsSyntheticMedia` は `videos().list(part='status')` では返らない。確認は `videos().update` のレスポンス（`true`）を使う。

## 未確認

- 実際の残クォータ。上記は自分のコマンド履歴からの試算。
- 公開後の継続率（Studio手読み）とスマホ実機のUI被り。
