# クォータ回復後の実行手順（2026-11-30 18:52 JST 時点）

## 現在の状態

- 予約済み9本（すべて `private` / `publishAt` 設定済み）:
  - 12/1 20:00 `Pjkg5c1zNwk`（sakoku）
  - 12/2 20:00 `U-woL00x7DU`（hinoeuma）
  - 12/3 20:00 `n7xb8RTCVFU`（cold_bath）
  - 12/4 20:00 `_o2Y13lUPKY`（winter_sunrise）
  - 12/5 20:00 `UPQevZo32RY`（edo_soba）
  - 12/8 20:00 `j3Mdsn_NzI4`（mountain_extremes）
  - 12/9 20:00 `jf2oXSyv7mE`（earliest_sunset）
  - 12/10 20:00 `7Zu05Dfwjm4`（autumn_equinox）
  - 12/11 20:00 `YEPkA0S6uPg`（typhoon_turn）
- 新ロット3本（`earliest_sunrise` / `typhoon_eye` / `tsunami_surge`）は動画・投稿パック・spec完成。YouTube未アップ。
- X予約はID確定6本（12/1〜5・12/8の20:05）のみ完了。残り6本は最終ID確定後に予約する。
- PR #35はマージ済み（マージコミット `5a952bd`）。未追跡の一時ファイルはPRに含まれていない。
- Google API クォータは太平洋時間 0:00（冬季は日本時間 17:00）に回復。APIに残クォータを返すエンドポイントはない。
- Short 1本のAPIアップは約2,100ユニット。1日3本までが安全。

## 実行予定

| 実行時刻（JST） | 内容 | 目安 |
|---|---|---|
| 2026-12-01 17:10 | `scripts/upload_newlot.py` で新ロット3本をアップ・予約（12/6・7・12 20:00） | 約6,300 |

## 待機ジョブの扱い（必須）

端末ジョブはセッション終了で消えることが実際に起きた。待機ジョブにだけ依存しないこと。

1. 待機ジョブを作った直後に `terminal list` / `terminal read` で実在を確認する。
2. **実行直前にも必ず `terminal list` / `terminal read` で running を確認する。**
3. 消えていたら、同じコマンドをすぐ手動実行する:

```bash
cd E:/rekishikaisetu-honnoji
PYTHONUTF8=1 C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/upload_newlot.py
```

4. セッションを跨ぐ確実性が必要なら、OSスケジューラ（`schtasks`）に登録して端末ジョブに依存しないようにする。現時点では未登録。

待機ジョブの作成履歴: `term-aab1149c-1`（2026-12-01 17:10 JST 実行、2026-11-30 18:51 に実在確認済み）。ただし 2026-11-30 時点の `terminal list` では端末が一覧に無い。実行直前の確認が必須で、消えていれば上記の手動実行、`schtasks` 登録に切り替える。

## 実行前のゲート

```bash
cd E:/rekishikaisetu-honnoji
.venv/Scripts/python.exe scripts/procedure_gate.py check
PYTHONUTF8=1 C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/yt_api.py whoami
PYTHONUTF8=1 C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/check_slots.py --days 14
```

- 手順確認は24時間で切れる。切れていたら `read_procedure.py` と確認問題をやり直す。
- `whoami` が `invalid_grant` なら、ユーザーが `yt_api.py auth` を実行する。

## 実行後の確認

```bash
PYTHONUTF8=1 C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/verify_after_replace.py
PYTHONUTF8=1 C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/check_slots.py --days 14
```

- 12本すべて `private` / `publishAt` 台帳一致 / タグ8件以上 / 字幕ja / 旧ID（`deleted` / `superseded`）がAPI上0件。`scripts/verify_after_replace.py` が新ロット3本を含む12本を検査する。
- 同時刻の重複なし。
- `containsSyntheticMedia` は `videos().list` で返らない。`videos().update` のレスポンスで `true` を確認する。
- `upload_newlot.py` はアップ成功・予約未完了の途中状態で再実行すると `yt_api.cmd_upload` の登録済みガードで停止する。その場合は予約・タグ・AI開示を手動で仕上げてから台帳へ `publishAt` を記録する。

## X予約のID制約

- 予約済み6本: `Pjkg5c1zNwk` / `U-woL00x7DU` / `n7xb8RTCVFU` / `_o2Y13lUPKY` / `UPQevZo32RY` / `j3Mdsn_NzI4`（各20:05）。
- 未予約6本: 12/9・10・11の3本は差し替え後の新ID、12/6・7・12の3本は12/1アップ後の新IDで予約する。旧ID・未確定IDは絶対に貼らない。
- 自動化Chromeのプロファイルが他プロセスに占有され、Cookie複製でもXログインが引き継がれなかった。CDPが空くか、ユーザーが別プロファイルでログインするまで残り3本は不可。

## 未確認

- 実際の残クォータ（試算のみ）。
- 公開後の継続率（Studio手読み）。スマホ実機UIはオーナー指示で不要。
