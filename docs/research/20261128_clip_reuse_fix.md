# 同一クリップの再利用を解消する（2026-11-28〜30）

## 問題

オーナー指摘: 「同じクリップを2回以上同じ動画につかうのは違和感がすごい」。

実態を確認した結果:

| slug | 状況 |
|---|---|
| `cold_bath` / `winter_sunrise` / `edo_soba` / `mountain_extremes` | `clip2` / `clip3` / `clip4` のmd5が完全一致（制作時にclip2をコピーして要件を埋めていた） |
| `sakoku` / `hinoeuma` | `clip1`〜`clip4` は異なるが、終端シーンが `clip1` を再利用 |
| 全6本 | `solo_spec.build()` の既定では終端シーンの `vid` が `clip1` になる |

## 修正

- 4本の `clip3` / `clip4` / `clip5` と、比較実験2本の `clip5`、合計14本をFreeVideoで新規生成する。既存のコピーは `assets/<slug>/fv/old/` へ退避。
- 各生成器の終端シーン `vid` を `assets/<slug>/fv/clip5.mp4` に設定した（再生成しても元に戻らないようにコードへ反映）:
  - `scripts/gen_solo_experiment_person.py`（sakoku・hinoeuma）
  - `scripts/gen_solo_cold_bath.py`
  - `scripts/gen_solo_winter_sunrise.py`
  - `scripts/gen_solo_edo_soba.py`
  - `scripts/gen_solo_mountain_extremes.py`
- 人物は冒頭クリップ（各本の `clip1`）のみ。新規クリップには人物・文字・現代物を入れない。
- 生成後、6本を再描画し、全シーンの `vid` が互いに異なることをmd5とフレームで確認してから投稿パックを作り直す。

## 差し替え予算の分割

CDPアップロードで先の3本をLarge Uploadクォータなしで差し替えたため、残り3本（約6,306ユニット）は11/29 17:00 JSTのクォータ窓で実行できる。

| 日（JST 17:00以降） | 対象 | 公開日 |
|---|---|---|
| 2026-11-29（CDPで完了） | `sakoku` / `hinoeuma` / `cold_bath` | 12/1 / 12/2 / 12/3 |
| 2026-11-29 17:00以降（API方式） | `winter_sunrise` / `edo_soba` / `mountain_extremes` | 12/4 / 12/5 / 12/8 |

- [x] 14本の新規クリップ生成とmd5確認（全14本、6本すべて5クリップ一意）
- [x] 生成器の再実行・specゲート・6本再描画（check_short_evidence exit 0／WARN 9件、ffprobe 52.5〜57.6秒）
- [x] 11/29の3本差し替え（CDPで非公開アップ → APIで同時刻予約・タグ・AI開示 → 旧ID削除。完了）
  - `sakoku`: `_MyERLN94-c` → `Pjkg5c1zNwk`（12/1 20:00）
  - `hinoeuma`: `CKuwF7lJpog` → `U-woL00x7DU`（12/2 20:00）
  - `cold_bath`: `MwRrMU8NGw0` → `n7xb8RTCVFU`（12/3 20:00）
  - 3本とも private / publishAt / tags 8件 / 字幕 ja / synthetic true を確認。旧IDは削除済み（hinoeumaは過去の旧ID `xjgG6JdyME8` も含め deleted に記録）。
- [x] 残り3本差し替え（11/29 17:00 JST、API方式で完了）
  - `winter_sunrise`: `DcnTyCM8KMk` → `_o2Y13lUPKY`（12/4 20:00）
  - `edo_soba`: `Awcs4EE0NzY` → `UPQevZo32RY`（12/5 20:00）
  - `mountain_extremes`: `eFBN1EDGa78` → `j3Mdsn_NzI4`（12/8 20:00）
  - 9本すべて `private` / `publishAt` 台帳一致 / タグ8件以上 / 字幕ja / 旧ID削除を `scripts/verify_after_replace.py` で確認。`check_slots.py --days 14` で同時刻重複なし。
  - 最後の3本（`_o2Y13lUPKY` / `UPQevZo32RY` / `j3Mdsn_NzI4`）は `videos().update(part='status')` のレスポンスで `containsSyntheticMedia=true` を確認済み（`videos().list` は当該フィールドを返さないため更新レスポンスを使用）。
- [x] 台帳・記録の更新とコミット

## 未確認

全6本の差し替えが完了し、9本の予約が確定した。残る未確認は公開後の継続率とスマホ実機UIのみ。
