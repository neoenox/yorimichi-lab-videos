# 公開前QAの修正と差し替え完了（2026-11-28）

## 判定

公開前UI QA（`20261128_prepublication_ui_qa.md`）で指摘された単語・数値途中の改行は3本すべて修正・再描画し、実フレームで解消を確認した。当日は4本の新規アップでクォータ残りが約1,600ユニットだったため差し替えを保留したが、**2026-11-28 17:23 JST にクォータ回復後、3本すべて差し替え完了**した。

- 実行: `upload --new-version` → 処理完了待ち → `cmd_schedule(..., synthetic=True)` → `yt.save_ids_atomic()` で `publishAt` 書き戻し → 旧3IDだけ個別削除。
- コスト見積もり: 3×2,102 = 6,306ユニット。Google APIに残クォータの読み取り手段はない。
- 旧版は削除前にすべて `private` であることを確認済み。`delete-superseded` は使っていない。

## 修正済みの3本

| slug | 修正 | 尺 | 旧ID（削除済み） | 新ID | 予約（JST） |
|---|---|---|---|---|---|
| `solo_hinoeuma` | scene2 に読点を追加し「火事が多／い」「丙午／生まれ」「変わ／った」を解消。台本92字→91字 | 52.47秒 | `xjgG6JdyME8` | `CKuwF7lJpog` | 12/2 20:00 |
| `solo_edo_soba` | 「区別される、とされます」「節分が12月に来る年もありました」に変更 | 52.93秒 | `RBvI_H3J5vo` | `Awcs4EE0NzY` | 12/5 20:00 |
| `solo_mountain_extremes` | answer を `富士山3776m・弁天山6.1m` に短縮し、数値分割を解消。「自然の山」条件は notes／シーン／claims に維持 | 57.23秒 | `H34gTvrXkEI` | `eFBN1EDGa78` | 12/8 20:00 |

- 生成器: `scripts/gen_solo_experiment_person.py:118-119`、`scripts/gen_solo_edo_soba.py:41`、`scripts/gen_solo_mountain_extremes.py:135`
- spec は3本とも `check_short_evidence.py` exit 0（WARN 4件のみ）。
- 投稿パック `upload/short_solo_{hinoeuma,edo_soba,mountain_extremes}/` は修正後の動画・字幕・概要欄で再パック済み。
- 確認フレーム: `cache/_experiment_frames/hinoeuma_26.0.png`、`edo_soba_22.0.png`、`mountain_extremes_54.0.png`（いずれも git 跟踪外）。
- `sakoku`、`cold_bath`、`winter_sunrise` は差し替え不要。音声QAは6本すべてで差し替え根拠なしだった。

### 差し替え後のAPI確認（2026-11-28 17:24 JST）

- 新3本: `privacyStatus=private`、`uploadStatus=processed`、`publishAt` は元の日本時刻のまま（`11:00:00Z`）。字幕は `captions ok`。
- `check_slots.py --days 14` で6本の予約を確認。同時刻の重複なし。
- 旧3IDは `videos().list` で0件、台帳では `deleted` に移動、`superseded` は空。
- `videos().list(part='status')` は `containsSyntheticMedia` を返さないため読み戻しに使えない。`videos().update(part='status', body=...)` のレスポンスで6本すべて `containsSyntheticMedia=true` を確認（新3本へ再設定済み、`google-api-python-client 2.202.0` の discovery schema に当該フィールドあり）。


## クォータ回復後に実行する手順

各 slug について、**旧版を削除する前に**新IDを同時刻で予約する。旧版は private のままだが、予約時刻が来ると公開されるため、二重公開を避けるため新予約後に削除する。

```bash
# 1) 新バージョンを非公開アップ（旧IDは superseded に記録される）
PYTHONUTF8=1 C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe \
  scripts/yt_api.py upload short_solo_hinoeuma --new-version
# 出力された "video id XXXX" を NEW_ID として使う

# 2) 同じ日時で予約。synthetic フラグは CLI に無いため python から直接呼ぶ
PYTHONUTF8=1 C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe -c "
import importlib.util
sp = importlib.util.spec_from_file_location('yt', 'scripts/yt_api.py')
yt = importlib.util.module_from_spec(sp); sp.loader.exec_module(yt)
yt.cmd_schedule('NEW_ID', '2026-12-02 20:00', synthetic=True)
"
```

`yt_api.py upload --new-version` は台帳の `video_id` を新IDへ更新し、旧IDを `superseded` に追加する。予約後に `publishAt` を台帳へ書き戻す（例）:

```bash
PYTHONUTF8=1 C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe -c "
import importlib.util
sp = importlib.util.spec_from_file_location('yt', 'scripts/yt_api.py')
yt = importlib.util.module_from_spec(sp); sp.loader.exec_module(yt)
d = yt.load_ids()
d['short_solo_hinoeuma']['publishAt'] = '2026-12-02T11:00:00Z'
yt.save_ids_atomic(d)
"
```

残りの2本も同じ要領で、`2026-12-05 20:00`（`edo_soba`）と `2026-12-08 20:00`（`mountain_extremes`）で予約する。

`yt_api.py delete-superseded` は台帳内の**他案件の保留ID**（`21_venus_day`／`28_yamazaki`×2／`29_shizugatake`×2／`32_komaki`／`33_mikatagahara`×2／`34_anegawa`、計6キー9件）もまとめて削除するため、今回は使わない。今回の3旧IDだけを API で削除し、`superseded` から `deleted` へ移す。削除前に各動画が `private` であることを `videos().list(part='status')` で確認する。

## 修正後動画レビューの採否（2026-11-28）

再描画した3本に `script_review_video.py` を再実行し、`out/review_google_video_solo_{hinoeuma,edo_soba,mountain_extremes}.md` を更新した。AI総評は3本とも「修正必要」だが、原文・kana・実フレームで照合した結果、追加の再描画は行わない。

| 指摘 | 判断 | 根拠 |
|---|---|---|
| hinoeuma: 全角「25％」と半角「%」の混在 | 不採用 | 全角は `notes`（説明欄の補足）にのみ存在し、字幕SRTとナレーションは半角「25%」。画面上の混在は生成物で未確認 |
| hinoeuma: 「0.3パーセント減」が他と表記不統一 | 不採用 | 音声をそのまま読み上げるための台本文であり、SRTも一致。表記揺れはあるが事実に影響しない |
| hinoeuma: 末尾の結論カードが読み上げられない | 不採用 | 結論カードは冒頭と末尾に表示する設計（cta=false）。ナレーション末尾の「出典は説明欄に」と役割が異なる |
| hinoeuma: 「結婚の迷信へ変わった／とされます」 | 保留 | 旧指摘の「変わ／った」は解消済み。助詞前の改行は残るが、意味は通じるため再描画の根拠にしない |
| edo_soba: 「太陽太陰暦」の誤字 | 不採用 | 生成器・spec・SRT・説明欄いずれにも「太陽太陰暦」は存在せず、正しい「太陰太陽暦」のみ。AIの誤読 |
| edo_soba: 「風土記」の読み | 不採用 | kanaは `フ'ウ/ドキ'`（ふうどき）で正しい |
| mountain_extremes: 「水準測量」の区切れ | 不採用 | kanaは `ス'イ/ジュンソ'クリョオ`（すいじゅんそくりょう）で正しい |
| mountain_extremes: 「1003山」の読み | 保留 | kanaは `セ'ン/サン'ヤマ`。国土地理院の資料名に読み仮名の明記がなく、修正根拠がないため現状維持 |
| 3本: 下部字幕とYouTube UIの重なり | 実機確認に委ねる | 静止画では YouTube側のオーバーレイを再現できない。差し替え判断には使わない |

差し替え時に追加修正を入れる場合は、この表の「保留」を再評価する。現時点では3本の再描画は完了済みとみなす。

## 未確認

- 差し替え後の API 状態は上節のとおり確認済み。未確認はスマホ実機の UI オーバーレイと全編実聴のみ。
- 3本の全編実聴とスマホ実機UIは、いずれも公開前QAで「機械・静止画で確認した範囲」にとどまる。
