# 公開前 UI／字幕レイアウト QA（2026-11-28）

**12/1公開前に差し替えが必要か: yes**

根拠：12/1 20:00 JST 公開の `sakoku` 自体は minor のみで差し替え不要だが、同じ予約枠の `hinoeuma`（12/2）、`edo_soba`（12/5）、`mountain_extremes`（12/8）に「単語・数値の途中で改行される」major が残っている。特に `mountain_extremes` の末尾結論カードは数値 `6.1m` が `6` / `.1m` に分割されており、結論が台無しになっている。公開開始日までにこれら3本の差し替え準備（再描画は親が判断）が必要。画面下部の安全域そのものは6本とも設計上問題なし（後述）。

## 検査条件と使ったコマンド

- 対象：`out/short_solo_<slug>.mp4` 6本（すべて 1080x1920 / 30fps、52.5〜57.6 秒）。
- ffprobe で長尺・解像度を確認：

  ```bash
  ffprobe -v error -show_entries format=duration -show_entries stream=width,height,r_frame_rate \
    -of default=noprint_wrappers=1 out/short_solo_<slug>.mp4
  ```

- 全編を 0.5 秒間隔で抽出（1 秒間隔の走査と末尾 0.5 秒間隔の精査を兼ねる）。ファイル名の PTS がそのまま 0.5 秒単位の時刻：

  ```bash
  ffmpeg -hide_banner -loglevel error -i out/short_solo_<slug>.mp4 \
    -vf "fps=2,scale=360:-1" -fps_mode passthrough -frame_pts 1 \
    cache/_experiment_frames/uiqa_<slug>/pts_%d.png
  ```

- 詳細確認用に元解像度フレームを抽出：

  ```bash
  ffmpeg -hide_banner -loglevel error -ss <t> -i out/short_solo_<slug>.mp4 \
    -frames:v 1 -y cache/_experiment_frames/uiqa_<slug>/hi_t<t>.png
  ```

- コンタクトシート（1 秒間隔の `overview_*.png`、末尾 12 秒を 0.5 秒間隔にした `tail_*.png`、安全域ガイド付き `tail_guides_*.png`）は一時スクリプト `cache/_experiment_frames/uiqa_make.py` で生成。いずれも `cache/` 配下で git 跟踪外。動画の再エンコード・再描画・spec/prompts の変更は行っていない。
- 既存の `out/review_google_video_solo_*.md` と `cache/_experiment_frames/*_final2.png` も参照したが、判定はすべて現在の mp4 から抽出したフレームを直接見て行った（既存レビューは動画より古いものがあるため）。

### 安全域の実測（確認した事実）

字幕ボックス（濃紺 RGB≈(4,23,34)）を全フレームで走査した結果、6本とも共通：

- 下端位置：フレーム高の **80.0〜80.2%**（= 画面下端から 19.8〜20.0% 上方、元解像度で y≈1536〜1540/1920）。すなわち「下部 20% の危険域」のすぐ上に収まっている。
- 左右：左余白 ≈4.7〜5.0%、右余白 ≈11.1%（右側 UI ボタン列を避ける片寄せ配置）。
- 文字のボックス外への欠切れ・はみ出し、文字同士／中央カードとの重なりは、抽出した全フレームで未検出。
- 例外：静止画上でコントラストが落ちている箇所が1件（edo_soba 冒頭、後述 minor）。

## 動画ごとの結果

判定凡例：**major** = 単語・数値の途中の改行など、公開前に直すべきレイアウト不備。**minor** = 助詞だけの短い行・背景との違和感など、差し替えの判断を変えない範囲。

| 動画（公開） | 重大度 | 該当タイムスタンプ | 確認した事象 | 確認フレーム | 差し替え要否 |
|---|---|---|---|---|---|
| sakoku（12/1 20:00） | minor | 0〜2s | 上部見出し・中央カード・下部字幕にほぼ同じフック文が3重表示され視線が散る | `cache/_experiment_frames/uiqa_sakoku/overview_00.png` | 不要 |
| sakoku | minor | 49〜52s | 下部字幕「出典は／説明欄にまとめています」：1行目が3文字で短い | `cache/_experiment_frames/uiqa_sakoku/overview_04.png` | 不要（差し替え時に改善可） |
| sakoku | （解消済み） | 41〜43s | 旧レビューの「使わ／れたのは1853年」は現動画では「使われたのは1853年」に修正済み | `cache/_experiment_frames/uiqa_sakoku/hi_t42.png` | — |
| hinoeuma（12/2 20:00） | **major** | 22〜24s | 下部字幕「江戸時代には／丙午の年は火事が多／いとされました」：形容詞「多い」の途中で改行 | `cache/_experiment_frames/uiqa_hinoeuma/hi_t22.png`, `overview_01.png` | **要** |
| hinoeuma | **major** | 25〜28s | 下部字幕「八百屋お七が丙午／生まれとされて」：「丙午生まれ」の途中で改行 | `cache/_experiment_frames/uiqa_hinoeuma/hi_t28.png`, `overview_02.png` | **要** |
| hinoeuma | **major** | 29〜31s | 下部字幕「結婚の迷信へ変わ／ったとされます」：動詞「変わった」の途中で改行（旧レビュー未記載の追加箇所） | `cache/_experiment_frames/uiqa_hinoeuma/hi_t29.png` | **要** |
| hinoeuma | minor | 48〜50s | 下部字幕「出典は／説明欄に／まとめています」：3行分割で1行目が3文字 | `cache/_experiment_frames/uiqa_hinoeuma/overview_04.png` | 差し替え時に改善可 |
| hinoeuma | （解消済み） | 28〜31s | 旧レビューの「メイシン」カタカナ表記は現動画では「迷信」に統一済み | `cache/_experiment_frames/uiqa_hinoeuma/hi_t29.png` | — |
| cold_bath（12/3 20:00） | minor | 0〜11s | 冒頭女性クリップは部屋着（ベージュの長袖上下）に修正済みだが、背景は浴槽・蛇口・タイルの浴室のままで「部屋着×浴室」の矛盾が残る。タオルを持っているため「入浴前」と読めなくもないが、室内着のまま浴室に立つ違和感は残る | `cache/_experiment_frames/uiqa_cold_bath/hi_t0.png`, `hi_t4.png`, `overview_00.png` | 不要（差し替え時に改善可） |
| cold_bath | minor | 19〜20s | 下部字幕「入浴は必ずしも禁止では／ないとしています」：「ではない」が分割 | `cache/_experiment_frames/uiqa_cold_bath/overview_01.png` | 不要 |
| cold_bath | minor | 45〜47s | 下部字幕「個別の医師の指示に／従ってください」：「に／従って」で分割 | `cache/_experiment_frames/uiqa_cold_bath/overview_04.png` | 不要 |
| cold_bath | minor | 0〜7s | 中央の出典帯が女性の手元・タオル部分に重なる（帯自体が暗いため文字は読める） | `cache/_experiment_frames/uiqa_cold_bath/hi_t0.png` | 不要 |
| cold_bath | minor | 49〜52s | 下部字幕「出典は／説明欄にまとめています」 | `cache/_experiment_frames/uiqa_cold_bath/overview_04.png` | 不要 |
| winter_sunrise（12/4 20:00） | minor | 3〜5s | 下部字幕「答えは／ちがいます」：1行目が短い（表記のひらがな化は別タスクの指摘で、レイアウト上は minor） | `cache/_experiment_frames/uiqa_winter_sunrise/overview_00.png` | 不要 |
| winter_sunrise | minor | 54〜56s | 下部字幕「出典は／説明欄にまとめています」 | `cache/_experiment_frames/uiqa_winter_sunrise/overview_04.png` | 不要 |
| edo_soba（12/5 20:00） | **major** | 19〜21s | 下部字幕「大晦日そばとは区別され／るとしています」：動詞「区別される」の途中で改行 | `cache/_experiment_frames/uiqa_edo_soba/hi_t19.png`, `overview_01.png` | **要** |
| edo_soba | **major** | 22〜24s | 下部字幕「節分が12月に来るこ／ともありました」：重点確認箇所。助動詞相当の「こと」が跨がって改行（旧レビューと同一箇所が未修正） | `cache/_experiment_frames/uiqa_edo_soba/hi_t22.png`, `hi_t23.png` | **要** |
| edo_soba | （解消済み） | 28〜32s | 重点確認箇所の「当月の節分には年越蕎麦」は現動画では改行されず1行に収まっている（旧レビューの「年／越蕎麦」は解消） | `cache/_experiment_frames/uiqa_edo_soba/hi_t30.png`, `overview_02.png` | — |
| edo_soba | minor | 0〜7s | 中央の出典帯が着物の明るい帯の上に重なりコントラストが低下（文字は読める） | `cache/_experiment_frames/uiqa_edo_soba/overview_00.png`, `hi_t19.png` | 不要（差し替え時に改善可） |
| edo_soba | minor | 49〜52s | 下部字幕「出典は／説明欄にまとめています」 | `cache/_experiment_frames/uiqa_edo_soba/overview_04.png` | 不要 |
| mountain_extremes（12/8 20:00） | **major** | 53〜56.5s（末尾まで） | 重点確認箇所。末尾結論カードが「富士山3776m・弁天山6」/「.1m（自然の山）」と分割され、数値 `6.1m` が途中で切れる。0.5秒間隔で末尾まで確認したが修正されたフレームはなし | `cache/_experiment_frames/uiqa_mountain_extremes/hi_t54.png`, `tail_01.png`, `tail_02.png`, `tail_guides_01.png` | **要（最優先）** |
| mountain_extremes | minor | 23〜25s | 下部字幕「富士山（剣ヶ峯）3776メートル／で載っています」：2行目頭に助詞「で」が stranded。1行目はボックス右端まで約86%とやや窮屈だが欠切れはなし | `cache/_experiment_frames/uiqa_mountain_extremes/hi_t23.png`, `overview_01.png` | 差し替え時に改善可 |
| mountain_extremes | minor | 44〜46s | 下部字幕「地形図に記された自然の山と／して6.1メートルで…」：「として」が分割 | `cache/_experiment_frames/uiqa_mountain_extremes/overview_03.png` | 差し替え時に改善可 |
| mountain_extremes | minor | 53〜56.5s | 下部字幕「出典は／説明欄にまとめています」 | `cache/_experiment_frames/uiqa_mountain_extremes/overview_04.png`, `tail_02.png` | 差し替え時に改善可 |
| mountain_extremes | minor | 0〜2s | 上部見出し・中央「高低の定義は？」・下部字幕に似た問いかけが3箇所に分散 | `cache/_experiment_frames/uiqa_mountain_extremes/overview_00.png` | 不要 |

### 人物の有無（比較条件の確認）

- `sakoku`：**人物あり**。0〜7s の海辺を歩く黒いマントの後ろ姿（`overview_00.png`）／49〜52s の着物で街路を歩く後ろ姿（`overview_04.png`）で確認。
- `hinoeuma`：**人物なし**。全編を 1 秒間隔で走査したが、焚き火・ベビーベッド・提灯・夕暮れの枝などの背景のみで人物は確認できなかった（`overview_00.png`〜`overview_04.png`）。
- したがって「sakoku（人物あり）／hinoeuma（人物なし）」の比較条件は満たされている。

## 静止画では判断できないこと（実機確認が必要な項目）

以下は YouTube Shorts の実機 UI オーバーレイで、抽出フレームには焼き込まれていない。静止画では再現できないため、ここでは結論を出さない。

1. **画面下部のチャンネル名・説明文・BGM 情報との重なり**：字幕ボックスの下端は画面下端から 19.8〜20.0% の位置で、下部 20% の危険域の境界ぎりぎり。実機では caption が2行以上になる場合や小さい画面で UI が上に伸びる場合、字幕下端と重なる可能性がある。6本とも実機プレビューで確認すること（特に `edo_soba` の旧レビュー指摘箇所）。
2. **右側のいいね／コメント／共有ボタン列との重なり**：字幕ボックスの右余白は約11.1%でボタン列の手前まで来ている。ボタンの実寸・端末幅によっては文字の右端が近づくため実機確認が必要。
3. **プログレスバー・シーク操作時の表示**：静止画には出ない。
4. **端末差（アスペクト比・安全域・フォント描画）による改行位置の変化**：ffmpeg 抽出フレームは 1080x1920 の1条件のみ。端末側のスケールで折り返し位置が変わる可能性は否定できない。
5. **極短時間のフラッシュや1フレームのみの文字化け／重なり**：0.5 秒間隔抽出では取りこぼす可能性がある。
6. **音声との同期・読み間違い**：本 QA の対象外（別タスクの音声 QA で確認）。

## 既存レビューとの差分（参考）

現動画を直接確認した結果、旧レビューの指摘のうち次は解消済みだった：`edo_soba` の「年／越蕎麦」、`sakoku` の「使わ／れたのは」、`hinoeuma` の「メイシン」、`cold_bath` の冒頭ダウンコート（部屋着に変更済み）。一方で未解消なのは `mountain_extremes` 末尾カードの数値分割、`hinoeuma` の3箇所の単語途中改行、`edo_soba` の「来るこ／ともありました」と、全6本に共通する「出典は／説明欄にまとめています」の短い1行。旧レビューをそのまま差し替え判断に使わず、現動画のフレームを優先した。
