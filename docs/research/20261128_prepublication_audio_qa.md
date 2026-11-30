# 公開前 音声・ナレーション整合 機械検査（2026-11-28）

**12/1公開前に差し替えが必要か: no**
機械検査では、6本すべてに AAC/48kHz/stereo の音声ストリームがあり、integrated loudness は -14.0〜-14.3 LUFS、true peak は -1.4/-1.5 dBFS、想定外の無音・クリップ・NaN/Inf は検出されなかった。旧レビューの音声指摘（cold_bath の「ユサメ」「小児科医」、mountain_extremes の「エム」「おおかたふじ」）は、現行の spec/kana/pron で修正済みで、動画はその後に再生成されている。ただしエージェントは実聴できず、発音の最終確認は人間による視聴が必要である（下記「実聴が必要な範囲」）。

- 検査対象: `out/short_solo_<slug>.mp4`、`data/short_solo_<slug>.json` の `scenes[].text`、`out/short_solo_<slug>_kana.txt`、`data/<slug>_pron.json`、`out/review_{google_video,chatgpt}_solo_<slug>.md`
- 実施しなかった操作: 動画の再描画、`script_review.py` / `script_review_video.py` の再実行、YouTube API、他ファイルの変更、コミット

## 動画ごとの結果

凡例（根拠コマンド）: `F` = ffprobe（ストリーム/尺）、`E` = ffmpeg ebur128（LUFS/true peak）、`A` = ffmpeg astats（サンプルピーク/NaN 等）、`S` = ffmpeg silencedetect（3閾値）、`K` = JSON `scenes[].text` と kana の行照合＋pron 確認、`R` = 既存レビュー 2ファイル照合。コマンド全文は末尾「使ったコマンド」参照。

| slug | 尺（format / audio） | LUFS（I / LRA / true peak） | 無音区間 | クリップ | 未解決指摘 | 差し替え要否 | 根拠コマンド |
|---|---|---|---|---|---|---|---|
| `sakoku` | 52.533 s / 52.530 s | -14.3 LUFS / 1.5 LU / -1.4 dBFS | `-45dB:0.3s`・`-30dB:0.2s` なし。`-35dB:0.1s` で冒頭 0〜0.135 s と 0.588〜0.777 s（0.188 s）のみ（BGM 等で `-30dB` 未満の静まりはなし） | なし（sample peak 0.8434 / -1.48 dB、NaN/Inf 0） | Google: 「日本誌」を「にほんし」と読む（「にっぽんし」も可、任意の調整提案）。ChatGPT: 「黒沢翁満」の読み懸念は現台本で当該人名が削除され解消。「志筑忠雄」は kana に `シズ_キタダオ` 明示 | 不要（日本誌の読みのみ要実聴・任意） | `F, E, A, S, K, R` |
| `hinoeuma` | 51.867 s / 51.850 s | -14.1 LUFS / 1.5 LU / -1.5 dBFS | なし（`-35dB:0.1s` で冒頭 0〜0.114 s のみ） | なし（0.8444 / -1.47 dB、NaN/Inf 0） | 音声に関する未解決指摘なし。Google も「丙午」「八百屋お七」「速報値」の読みを確認済みと記載。数値の聞き取り・テロップ指摘は音声外（UI側） | 不要 | `F, E, A, S, K, R` |
| `cold_bath` | 55.867 s / 55.860 s | -14.2 LUFS / 1.2 LU / -1.5 dBFS | なし（`-35dB:0.1s` で冒頭 0〜0.153 s のみ） | なし（0.8424 / -1.49 dB、NaN/Inf 0） | 旧 Google レビューの「湯冷めを『ゆさめ』と誤読（0:05, 0:36）」「小児科医の不自然なイントネーション（0:39）」「熱がなければ大丈夫という断定」は、現行では kana `ユ'ザメ` / `イ'シノ/カイセツ` / `ネツ'ヤ/タイチョオガ'/ヨ'ケレバ`、pron `湯冷め:ユザメ` に修正済み。動画（02:36）は kana（02:34）・pron/spec（02:17）より後に再生成 | 不要（要実聴: ユザメの濁り・医師の読み） | `F, E, A, S, K, R` |
| `winter_sunrise` | 57.580 s / 57.580 s（video 57.567 s） | -14.2 LUFS / 1.4 LU / -1.5 dBFS | なし（`-35dB:0.1s` で冒頭 0〜0.165 s のみ） | なし（0.8457 / -1.46 dB、NaN/Inf 0） | 音声に関する未解決指摘なし。Google は「南中時刻」含め誤読なし・音割れ/無音なしと記載。ChatGPT の「ちがいます」表記等は音声外 | 不要 | `F, E, A, S, K, R` |
| `edo_soba` | 52.600 s / 52.590 s | -14.0 LUFS / 1.4 LU / -1.5 dBFS | なし（`-35dB:0.1s` で冒頭 0〜0.124 s のみ） | なし（0.8458 / -1.46 dB、NaN/Inf 0） | 旧 ChatGPT の「太陰太陽暦の読み指定」は現台本に語自体が不在。「文化11年」は `ブ'ンカジュウ/イチ'ネン`、「晦日」は `ミソカ'ソバ` と kana に明示。Google の「年越蕎麦がやや早口」は「修正不要」判定 | 不要 | `F, E, A, S, K, R` |
| `mountain_extremes` | 57.233 s / 57.230 s | -14.0 LUFS / 1.3 LU / -1.5 dBFS | なし（`-35dB:0.1s` で冒頭 0〜0.116 s のみ） | なし（0.8416 / -1.45 dB、NaN/Inf 0） | 旧 Google レビューの「m を『エム』と読む」「大潟富士を『おおかたふじ』と読む」「徳島市の不自然な区切り」は、現行では spec が「メートル／センチメートル」表記、kana が `メ'エトル` / `ゴセンチメ'エトル` / `オオガタ'/フジ` / `トク'シ/マシ`、pron が `大潟富士:オオガタフジ`。動画（02:27）は kana（02:24）・spec/pron（02:17）より後に再生成 | 不要（要実聴: メートル読み・大潟富士・徳島市のアクセント） | `F, E, A, S, K, R` |

補足: 全6本の音声コーデックは AAC、サンプルレート 48000 Hz、チャンネル布局 stereo。映像と音声の尺差は 0.003〜0.017 s（winter_sunrise のみ音声が 0.013 s 長い）で、実用上のズレではない。astats の `Peak count` は最大 2 サンプルで、いずれも 0 dBFS に達していない。

## 確認できた事実と限界

**機械的に確認できた事実**

1. 6本すべてで音声ストリームが存在し、48 kHz / stereo / AAC で尺も動画本文とほぼ一致する（`F`）。
2. Integrated loudness は -14.0〜-14.3 LUFS、LRA 1.2〜1.5 LU、true peak -1.4〜-1.5 dBFS。いずれも YouTube の再生正規化ターゲット（-14 LUFS）付近に揃っており、本編内で急な音量変化を示す値ではない（`E`）。
3. `silencedetect` で `-45dB:0.3s` および `-30dB:0.2s` の無音は 6本すべて 0件。`-35dB:0.1s` でも検出されたのは冒頭 0.11〜0.17 s の導入部のみで、sakoku の 0.588〜0.777 s（0.188 s）を除き、ナレーション途中の途切れを示唆する区間はない（`S`）。
4. サンプル最大値は 0.8416〜0.8458（0 dBFS 未満）、NaN/Inf/denormal はすべて 0。クリッピングの証拠はない（`A`）。
5. `scenes[].text` と kana のナレーション行（奇数行目）は 6本すべて一致。不一致に見える最終シーンは `text: ""` の `end: true` カードで、kana の「出典は、説明欄にまとめています。」はジェネレータが終端ナレーションとして付与する既定文字列であり、仕様どおり（`K`）。
6. 直近の修正はファイル上で反映済み。cold_bath は `湯冷め→ユザメ`（pron と kana の両方）、`小児科医→医師`、`熱や体調が良ければ` を確認。mountain_extremes は `メートル／センチメートル` 表記と kana `メ'エトル` / `センチメ'エトル` を確認（`K`, `R`）。
7. 既存レビューの音声関連指摘のうち、現行台本で解消済みのものと残るものを `R` で整理した（表の「未解決指摘」欄）。レビューファイルの更新時刻は cold_bath 01:57 / mountain_extremes 02:01 で、いずれも現行動画（02:36 / 02:27）より前である。

**推測・限界（確認できていないこと）**

- エージェントは音声を聴けないため、TTS が kana の指定どおりに発音しているか（特に濁り、長音、アクセント）は確認していない。ファイル上の修正と再生成時刻は「修正が施された」ことの証拠であり、「実際に正しく聞こえる」ことの証拠ではない。
- `silencedetect` は BGM/環境音が閾値を超えると無音を検出しない。BGM 下での一瞬のナレーション抜けや、息継ぎ・早口・不自然な間については機械的に判定できない。
- LUFS/peak は正常値だが、ナレーションと BGM の主観的な音量バランスや明瞭度は実聴が必要である。
- 旧レビューはハルシネーションを含み得るため、ここでは「指摘が存在した」ことと「現行ファイルで対応済みか」のみを扱い、指摘内容の真偽は断定していない。

## 人間による実聴が必要な範囲

公開前（12/1 20:00 JST までに）少なくとも以下をヘッドフォンで確認してください。いずれも機械検査では差し替え根拠が見つからなかったが、旧レビューで指摘された箇所である。
1. **cold_bath**: 0:05 と 0:36 の「湯冷め」が `ゆざめ`（濁りあり）と聞こえるか。0:34〜0:40 の「医師の解説」が旧版の「小児科医」のままになっていないか。冒頭 0:02〜0:04 が「熱や体調が良ければ」という条件付き表現になっているか。
2. **mountain_extremes**: 0:07 / 0:10 / 0:13 / 0:25 / 0:38 / 0:45 / 0:49 の単位が「メートル」「センチメートル」と読まれ、旧版の「エム」になっていないか。0:47 の「大潟富士」が `おおがたふじ` か。0:39〜0:41 の「徳島市」の区切り・アクセントが不自然でないか。
3. **sakoku**: 0:15〜0:18 の「日本誌」の読み（`にほんし` / `にっぽんし`）。任意の調整提案であり、聞いて違和感がなければ差し替え不要。
4. **全6本共通**: 冒頭と末尾のナレーションの切り出し（先頭 0.11〜0.17 s は無音だが、直後に文が始まるか）、文間の息継ぎ・早口、BGM に対するナレーションの明瞭度、字幕と音声の体感上の同期。

実聴の結果、上記1〜2で旧版の読みが残っていた場合のみ差し替えを検討してください。機械的な検査結果だけでは差し替え根拠はありません。

## 使ったコマンド

```bash
cd E:/rekishikaisetu-honnoji
for s in sakoku hinoeuma cold_bath winter_sunrise edo_soba mountain_extremes; do
  # F: ストリーム情報・尺
  ffprobe -v error \
    -show_entries format=duration,size,bit_rate \
    -show_entries stream=index,codec_type,codec_name,sample_rate,channels,channel_layout,bit_rate,duration,nb_frames \
    -of json out/short_solo_$s.mp4

  # E: ラウドネス / true peak（フレームログを抑制しサマリのみ）
  ffmpeg -hide_banner -nostats -i out/short_solo_$s.mp4 -map 0:a:0 \
    -af "ebur128=peak=true:framelog=quiet" -f null -

  # A: サンプルピーク / NaN・Inf / クリップの手がかり
  ffmpeg -hide_banner -nostats -i out/short_solo_$s.mp4 -map 0:a:0 \
    -af "astats" -f null -

  # S: 無音検出（3閾値）
  for t in "-45dB:d=0.3" "-30dB:d=0.2" "-35dB:d=0.1"; do
    ffmpeg -hide_banner -nostats -i out/short_solo_$s.mp4 -map 0:a:0 \
      -af "silencedetect=noise=${t%%:*}:d=${t##*:}" -f null - 2>&1 \
      | grep -E "silence_start|silence_end|silence_duration"
  done
done
# K: .venv/Scripts/python.exe で data/short_solo_<slug>.json の scenes[].text を
#    out/short_solo_<slug>_kana.txt の 0,2,4,... 行目と突き合わせ、
#    data/<slug>_pron.json の該当語を確認（スクリプトは一時実行のみ、リポジトリには残していない）
# R: out/review_google_video_solo_<slug>.md と out/review_chatgpt_solo_<slug>.md を
#    「読み|発音|途切|無音|音声|未解決|要確認|差し替|誤|修正」で grep し、該当行を通読
```

ログは OS の一時ディレクトリ（`%TEMP%/audioqa`）に保存し、リポジトリ内のファイルは本報告書のみを新規作成した。
