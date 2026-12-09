# 非公開動画の棚卸し（2026-12-09）

`data/short_ledger.csv`（2026-12-09 09:00 時点、重複除去後 242本）から、`privacy` が `public` 以外の **77本** を分類した記録。判定（E1改・E3改）のノイズを減らすのが目的。**削除はしていない**（破壊的な操作はオーナー確認後に行う）。

## 分類と件数

| 分類 | 件数 | 意味 | 推奨 |
|---|---|---|---|
| 予約済み | 12 | `private` だが `publishAt` が未来。公開待ち | 12/12 の 00:00 重複は 2026-12-09 09:12 に枠へ移して解決（下記） |
| 未公開のまま | 40 | 10月の長尺・旧Shorts。一度も公開していない | そのまま残す（公開していないので害がない） |
| 台帳に無い | 9 | Studio から手動アップロードした非公開。`slug` 空 | 内容を確認して台帳に載せるか、捨てるか決める |
| 旧版（公開済みと同タイトル） | 7 | 作り直して公開したが、旧版が非公開で残っている | `delete-superseded` の対象外。個別に削除候補 |
| superseded | 5 | 台帳の `superseded` に記録済みの旧版 | `yt_api.py delete-superseded` で削除できる |
| 公開後に非公開化 | 4 | 再生 >0 のあと非公開にした | 判定から外す。理由を `note` に残す |

## 解決済み: 12/12 に3本・うち2本が 00:00 公開予約 → 枠へ移動（2026-12-09 09:12）

| 公開日時(JST) | 尺 | 台帳slug | video_id | タイトル |
|---|---|---|---|---|
| 2026-12-12 12:00 | 43s | (なし) | `8ZZZsZBZ9Ms` | 新幹線の遅延は、平均で何秒？ |
| 2026-12-13 12:00 | 34s | (なし) | `IyQZd2l76kg` | 月は自転しているのに、なぜ同じ面しか見えない？ |
| 2026-12-12 20:00 | 45s | `short_oshogatsu_ocean` | `WFefhqrxS84` | 年末年始に人口は何人動く？ |

- 公開枠は **12:00 / 20:00 の1日2本**（オーナー承認済みの運用）。発見時は 12/12 が3本・うち2本が 00:00 だった。
- **修正内容**: `8ZZZsZBZ9Ms` を 12/12 00:00 → **12/12 12:00**、`IyQZd2l76kg` を 12/12 00:00 → **12/13 12:00**。空いていた 12/12 12:00 と 12/13 12:00 が埋まり、12/12・12/13 とも1日2本の枠に揃った。
- **方法**: `scripts/yt_api.py schedule <video_id> "YYYY-MM-DD HH:MM"`（日本時間）。**公開予約済み＝`private` + `publishAt` の動画は、API の `videos.update` で日時を変更できる**。Studio 画面を操作する必要はない。実行後に `videos.list(part='status')` で新しい `publishAt` を読み直して確認した。
- 00:00 になった原因は、どちらも **`data/youtube_ids.json` に無い手動アップロードの作り直し**（`slug` 空）。アップロード時に枠を指定していなかったため。
- `short_moon_synchronous` の台帳は `pf5iG1Ifaaw`（12/07 22:13 アップロード、非公開・再生0）を指したままで、**実際に予約されているのは別IDの `IyQZd2l76kg`**。作り直したときに台帳を更新していない（`slug` 空のまま残っている）。
- 新幹線の遅延も、`eP3QGMLkQ1g`（12/08 11:26、非公開）と `8ZZZsZBZ9Ms`（予約済み）の2本が存在し、どちらも台帳に無い。
- 残る枠の穴: **12/14 12:00 が空**（20:00 は `Qx5DlWFNn1w`）。次に埋めるのは未アップロードの4本（`edo_kuiki` / `buffett_96` / `giin_teisu_31` / `bonus_heikin_2026`）だが、`edo_kuiki` は「目視・連続再生・実聴が未確認」の記録が残っているため、公開前に確認が要る。

## 削除候補（旧版7本・superseded 5本）

`delete-superseded` が消す5本（台帳に記録済み）:

| slug | video_id | 尺 | タイトル |
|---|---|---|---|
| `29_shizugatake` | `ZfLdJYgThuU` | 964s | 【五時間で五十二キロ？】賤ヶ岳の戦い |
| `28_yamazaki` | `n4JEXCgciUc` | 789s | 【秀吉は遅参した？】山崎の戦い |
| `32_komaki` | `xoyPTPgWw-I` | 1042s | 家康の勝ちは本当か？ 小牧・長久手の戦い |
| `33_mikatagahara` | `mpJHV2MkIEE` | 807s | 【家康はなぜ出陣した？】三方ヶ原の戦い |
| `34_anegawa` | `Ahq-u66dR2M` | 753s | 【姉川は圧勝だった？】姉川の戦い |

`superseded` に無い旧版7本（公開済みと同タイトル・再生0。作り直しの旧版と推定）:

| slug | video_id | 公開日 | 尺 |
|---|---|---|---|
| `short_solo_literacy_shiga` | `EbpfxcnFb6k` | 2026-10-29 | 44s |
| `short_solo_carpenter10h` | `AqoBf49puh0` | 2026-10-29 | 46s |
| `short_solo_bath_hagaki` | `QuMxlXpWxfg` | 2026-10-29 | 39s |
| `short_solo_hanabi_kikin` | `7ldh8Or3Xog` | 2026-10-31 | 45s |
| `short_solo_jinko_suitei` | `NjGq2LpOvck` | 2026-10-31 | 45s |
| `short_solo_sushi_two` | `NIL-bJew-q0` | 2026-10-31 | 42s |
| `short_solo_yachin_rokubai` | `PkPEG1qgZlI` | 2026-10-31 | 42s |

これら7本は `superseded` に追記すれば `delete-superseded` の管理下に入る（追記は台帳の編集のみで、削除は別操作）。

## 台帳に無い非公開9本

| 公開日 | 尺 | video_id | タイトル |
|---|---|---|---|
| 2026-11-14 | 73s | `1vhIFZrNpdc` | 日の入りが一番早い日は、冬至？ |
| 2026-11-14 | 54s | `vB6DPqkW8Eo` | 除夜の鐘は、なぜ108回？ |
| 2026-11-14 | 65s | `i5OHpyxkyDM` | 年越しそばは、いつから食べられている？ |
| 2026-11-16 | 56s | `AOkbmQp3UGU` | 玉川上水は、誰が掃除していた？ |
| 2026-11-19 | 57s | `_zgyxN_o0iE` | 明治の郵便屋さんは、ピストルを持っていた？ |
| 2026-11-25 | 56s | `xGzxW6HW0vc` | 一メートルは地球の長さで決まっていた？ |
| 2026-11-29 | 58s | `FI6Bf2hoj1E` | 冬至が一番日の出が遅い日ではない？ |
| 2026-12-08 | 43s | `eP3QGMLkQ1g` | 新幹線の遅延は、平均で何秒？ |
| 2026-12-08 | 37s | `3i-8FGb4YZg` | 明治5年の12月は、なぜ2日で終わった？ |

`vB6DPqkW8Eo`（除夜の鐘）は公開済みの `qyceaNHazfw` と同題材の旧版。`FI6Bf2hoj1E`（冬至の日の出）は `jf2oXSyv7mE`（12/09 20:00 予約）と同題材。

## 公開後に非公開化した4本

| 公開日 | 尺 | video_id | 再生 | タイトル |
|---|---|---|---|---|
| 2026-11-09 | 58s | `NdsORT8RZH4` | 91 | 小春日和は、春の言葉じゃない？ |
| 2026-11-19 | 61s | `SAR6EXwQu6Q` | 1 | 伊能忠敬は、歩幅だけで日本地図を作った？ |
| 2026-11-25 | 49s | `uqnodkk9_Qo` | 78 | 1円玉は、作るのに1円以上かかる？ |
| 2026-12-08 | 34s | `_--xFnuaTtY` | 1 | 月は自転しているのに、なぜ同じ面しか見えない？ |

判定（E1改・E3改）の集計からは外す。理由が分かっているものは `note` 列に残す。

## 再現方法

```powershell
.venv\Scripts\python.exe scripts/yt_api.py stats --csv data/short_ledger.csv
.venv\Scripts\python.exe scripts/yt_api.py audit
```

`audit` は上の6分類を毎回出し直す。分類は `privacy` / `publishAt`（未来か） / `views` / `slug` / 同タイトルの公開済み / `superseded` で機械的に決まる。
