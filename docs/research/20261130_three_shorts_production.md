# 新ロット3本（2026-11-30）

| slug | 問い | 尺 | 予約（JST） | 出典 |
|---|---|---|---|---|
| `earliest_sunrise` | 一番日の出が早い日は夏至？ | 55.0秒 | 12/6 20:00（予定） | `20261130_solo_earliest_sunrise_sources.md` |
| `typhoon_eye` | 台風の目はなぜ静か？ | 51.0秒 | 12/7 20:00（予定） | `20261130_solo_typhoon_eye_sources.md` |
| `tsunami_surge` | 津波と高潮はどう違う？ | 57.9秒 | 12/12 20:00（予定） | `20261130_solo_tsunami_surge_sources.md` |

- 一次資料は国立天文台・気象庁の原文のみ。未確認の数値・因果関係は使っていない。
- 冒頭は各本で別のAI生成女性。9本目以降のサムネ重複を避けるため、3本のclip1 md5はすべて異なる。
- 1本の中のclip1〜clip5もmd5がすべて異なる。フレームで文字・電線・看板・帆船の不一致がないことを確認済み。
- 旧端末ジョブ `term-96b43b3c-9` はセッション終了時に消えていたため、12/1 17:10 JST 実行の待機ジョブを `term-aab1149c-1` として再作成済み（実在を terminal read で確認）。
- `check_short_evidence.py` は3本とも exit 0 / WARN 0。

## 公開

- 12/1 17:10 JSTに `scripts/upload_newlot.py` を実行する端末ジョブ `term-aab1149c-1` を作成済み。実行前に `terminal list` / `terminal read` で running を確認し、消えていれば手動実行または `schtasks` 登録に切り替える。
- 動画IDは予約後に台帳へ記録する。二重投稿は `yt_api.cmd_upload` の登録済みガードで防ぐが、アップ成功・予約未完了の途中状態で再実行するとガードで停止するため、その場合は予約・タグ・AI開示を手動で仕上げる。
- 空き枠は `check_slots.py --days 7` で確認済み（12/6・12/7・12/12 の20:00）。

## 未確認

- 公開後の継続率（Studio手読み）。
- スマホ実機のUI確認はオーナー指示で不要。
