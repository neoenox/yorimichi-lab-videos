# Google Flow 用プロンプト一式（12/12 の動画「婚姻数と離婚数」）

1本の動画に必要な**全カット（5本）**をまとめたもの。Flow に1本ずつ貼って生成し、書き出したファイルを `assets/marriage_divorce_2023/video/clip1.mp4` 〜 `clip5.mp4` として保存してください。

## 共通の指定（毎回コピーする）

- **解像度: 360p（縦 9:16）**。書き出しは 360p を選ぶ（低解像度でよい。こちらで後から 1080x1920 へ拡大する）
- 長さ: **8秒**（Flow の最短で可）
- カメラ: 動きは1カットに1つだけ（前進 or 固定 or ゆっくりパン）
- 人物を入れる場合は**顔が判別できない構図**（後ろ姿・手元・遠景）
- **文字・ロゴ・看板の文字を出さない**（読める文字は不可）
- 実在の人物・実在の場所の再現はしない（イメージ映像として）

## 生成するカット

### clip1（冒頭・0〜8秒 / 「婚姻数は47万組」）
```
Vertical 9:16 cinematic shot, slow dolly forward through a quiet Japanese
wedding chapel aisle at midday, empty wooden pews, soft daylight through
tall windows, dust motes in the light, calm and slightly melancholy mood,
shallow depth of field, no people, no text, no logos, no legible characters
```

### clip2（婚姻数の減少 / 8〜16秒）
```
Vertical 9:16 cinematic shot, close-up of two gold wedding rings resting on
a folded white cloth on a dark wooden table, gentle window light from the
left, very slow push in, quiet atmosphere, no hands, no people, no text,
no logos, no legible characters
```

### clip3（離婚数・書類の場面 / 16〜24秒）
```
Vertical 9:16 cinematic shot, an empty Japanese municipal office counter at
dusk, a single blank paper form and a pen on the counter, fluorescent light
mixed with blue evening light from the window, static camera, muted colors,
no people, no text, no logos, no legible characters
```

### clip4（率の話 / 24〜31秒）
```
Vertical 9:16 cinematic shot, aerial slow drift over a dense Japanese
residential district at blue hour, rows of rooftops and small streets,
windows beginning to glow, calm and neutral mood, no people, no text,
no logos, no legible characters
```

### clip5（締め / 31〜40秒）
```
Vertical 9:16 cinematic shot, wide view of a Japanese town at dawn, pale
sky with thin clouds, rooftops in silhouette, camera very slowly tilting up
toward the sky, quiet and spacious, no people, no text, no logos,
no legible characters
```

## 生成後の扱い（こちらでやること）

1. 書き出しは **360p（9:16）のままでOK**。こちらで **ffmpeg の lanczos で 1080x1920 に拡大**（`scale=1080:1920:flags=lanczos`）。9:16 でない場合は中央を cover で切る
2. 尺が8秒に満たない/超える場合は、シーンの尺に合わせて**ループまたはトリム**
3. `data/short_marriage_divorce_2023.json` の `scenes[].vid` を生成物に差し替え
4. `bg-check` → 描画 → フレーム目視 → アップロード → 12/12 20:00 に予約

## この動画の数字（画面・台本で使う）

厚生労働省「令和5年（2023）人口動態統計（確定数）の概況」

- 婚姻件数 **47万4741組**（前年 50万4930組より3万189組減）、婚姻率 3.9（前年 4.1）
- 離婚件数 **18万3814組**（前年 17万9099組より4715組増）、離婚率 1.52（前年 1.47）
- 出典: https://www.mhlw.go.jp/toukei/saikin/hw/jinkou/kakutei23/dl/02_kek.pdf
