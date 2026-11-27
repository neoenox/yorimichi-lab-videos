# 公開前QAの修正と差し替え保留（2026-11-28）

## 判定

公開前UI QA（`20261128_prepublication_ui_qa.md`）で指摘された単語・数値途中の改行は、3本すべて修正・再描画して実フレームで解消を確認した。ただし**差し替えアップロードは未実施**。当日の YouTube API クォータを試算すると残りが約1,600ユニットで、1本あたり約2,102ユニットの新バージョンアップができないため。

- 今日の消費見積もり: 新規4本のアップ 4×2,051 = 8,204、予約 4×51 = 204、合計約8,408／10,000。残り約1,592。
- 根拠: `scripts/replace_versions.py:50-51` の `COST_SHORT = 2102`、`scripts/daily_quota_run.py:191` の `short_upload` 2,051。
- Google API のクォータは太平洋時間 0:00（冬季は日本時間 17:00）に回復する。**2026-11-28 17:00 JST 以降**に改めて実行する。データ API 自体には残クォータを返すエンドポイントがなく、上記は自分のコマンド履歴からの試算である。

## 修正済みの3本

| slug | 修正 | 尺 | 旧ID（まだ予約済み） | 予約（JST） |
|---|---|---|---|---|
| `solo_hinoeuma` | scene2 に読点を追加し「火事が多／い」「丙午／生まれ」「変わ／った」を解消。台本92字→91字 | 52.47秒 | `xjgG6JdyME8` | 12/2 20:00 |
| `solo_edo_soba` | 「区別される、とされます」「節分が12月に来る年もありました」に変更 | 52.93秒 | `RBvI_H3J5vo` | 12/5 20:00 |
| `solo_mountain_extremes` | answer を `富士山3776m・弁天山6.1m` に短縮し、数値分割を解消。「自然の山」条件は notes／シーン／claims に維持 | 57.23秒 | `H34gTvrXkEI` | 12/8 20:00 |

- 生成器: `scripts/gen_solo_experiment_person.py:118-119`、`scripts/gen_solo_edo_soba.py:41`、`scripts/gen_solo_mountain_extremes.py:135`
- spec は3本とも `check_short_evidence.py` exit 0（WARN 4件のみ）。
- 投稿パック `upload/short_solo_{hinoeuma,edo_soba,mountain_extremes}/` は修正後の動画・字幕・概要欄で再パック済み。
- 確認フレーム: `cache/_experiment_frames/hinoeuma_26.0.png`、`edo_soba_22.0.png`、`mountain_extremes_54.0.png`（いずれも git 跟踪外）。
- `sakoku`、`cold_bath`、`winter_sunrise` は差し替え不要。音声QAは6本すべてで差し替え根拠なしだった。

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
PYTHONUTF8=1 .venv/Scripts/python.exe -c "
import json
p = 'data/youtube_ids.json'
d = json.load(open(p, encoding='utf8'))
d['short_solo_hinoeuma']['publishAt'] = '2026-12-02T11:00:00Z'
open(p, 'w', encoding='utf8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
"
```

残りの2本も同じ要領で、`2026-12-05 20:00`（`edo_soba`）と `2026-12-08 20:00`（`mountain_extremes`）で予約する。

`yt_api.py delete-superseded` は台帳内の**他案件の保留ID**（`21_venus_day` など6件）もまとめて削除するため、今回は使わない。今回の3旧IDだけを API で削除し、`superseded` から `deleted` へ移す。削除前に各動画が `private` であることを `videos().list(part='status')` で確認する。

## 未確認

- 差し替え後の API 状態（新IDの `publishAt`、`containsSyntheticMedia`、字幕、旧IDの削除）は未実施のため未確認。
- 3本の全編実聴とスマホ実機UIは、いずれも公開前QAで「機械・静止画で確認した範囲」にとどまる。
