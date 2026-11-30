# クォータ回復後の実行手順（2026-11-29 時点）

## 状態

- 新規3本（`earliest_sunset` / `autumn_equinox` / `typhoon_turn`）はCDPで非公開アップロードし、APIで12/9・10・11 20:00 JSTに予約済み（ID: `Ce7c8GDrOCo` / `73_m0nrDkA0` / `XDHa7R_uxHw`）。
- 既存6本の差し替えのうち11/29の3本（sakoku / hinoeuma / cold_bath）もCDPでアップ・予約・旧ID削除まで完了。残り3本はGoogleの本人確認ダイアログでCDP生成を中断したため、API方式で実行する。
- Google API のクォータは太平洋時間 0:00（冬季は日本時間 17:00）に回復する。データ API に残クォータを返すエンドポイントはない。

## 実行順序

| 実行時刻（JST） | コマンド | 必要ユニット（目安） |
|---|---|---|
| 2026-11-29 17:00以降 | 実行済み（`cache/replace_six.py 2`、3本とも新ID予約・旧ID削除完了） |
- 全9本の予約を `cache/verify_after_replace.py` で確認済み（private / publishAt / tags / 字幕 / 旧ID削除）。
- `replace_six.py 2` = `winter_sunrise` / `edo_soba` / `mountain_extremes`（公開 12/4・12/5・12/8）
- `upload_three.py` は実行済み。全作業が完了し、残る未確認は公開後の継続率とスマホ実機UIのみ。

どのスクリプトも再実行安全:

- `replace_six.py` は台帳の `video_id` が想定旧IDと一致しなければスキップし、`superseded` に旧IDが残っていれば先に新IDの `publishAt` を回復してから旧IDを削除する。
- `upload_three.py` は参考用として残すが、再実行すると台帳IDが見つかりスキップするため二重投稿は起きない。

## 実行後の確認

```bash
PYTHONUTF8=1 C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/check_slots.py --days 14
```

- 差し替え後に9本の予約（12/1〜12/11）がすべて `private` で `publishAt` を持つこと（新規3本は予約時に確認済み）。
- 同時刻の重複がないこと。
- 旧IDが削除され、台帳の `deleted` に移動していること。
- `containsSyntheticMedia` は `videos().list(part='status')` では返らない。確認は `videos().update` のレスポンス（`true`）を使う。

## 未確認

- 実際の残クォータ。上記は自分のコマンド履歴からの試算。
- スマホ実機のUI確認はオーナー指示で不要。AIレビューをチャット内で通すことをもって代替とする。

## X予約のID制約

- 今この時点でXに貼ってよいのは、IDが確定している6本（`Pjkg5c1zNwk` / `U-woL00x7DU` / `n7xb8RTCVFU` / `_o2Y13lUPKY` / `UPQevZo32RY` / `j3Mdsn_NzI4`）だけ。
- `Ce7c8GDrOCo` / `lQ4D6_C2_Uw` / `bbSk2SwikrY` は17:10の差し替えで旧IDになるため、今X予約に使うとリンク切れになる。差し替え完了後の新IDを確認してから予約する。
- 12/6・7・12公開の新ロット3本は、12/1 17:10のアップ完了まで動画IDが存在しない。アップ完了後にIDを取得してからX予約する。
