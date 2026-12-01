# 完全失業率2.4%のShort（shitsugyoritsu_2026_10）

2026-12-01 制作。題材は当日（12月1日 8:36 発表）の労働力調査 2026年10月分。ねらいは率の水準の解説ではなく、**「失業者」の定義と率の分母**を確かめること。背景は FreeVideo（MiniMax H3）のAI生成動画7本で、設問どおり**最初のクリップの最初のフレームに人物が写る**ようにした。

## 一次資料と確認した内容

| 資料 | URL | 確認した事実 |
| --- | --- | --- |
| 総務省 報道発表（令和8年12月1日） | https://www.soumu.go.jp/menu_news/s-news/01toukei04_01000309.html | 労働力調査（基本集計）2026年（令和8年）10月分を令和8年12月1日に公表 |
| 統計局 労働力調査 月次結果（2026年10月分） | https://www.stat.go.jp/data/roudou/sokuhou/tsuki/index.html | 就業者数6900万人（前年同月比35万人増）／完全失業者数169万人（同14万人減）／完全失業率（季節調整値）2.4%（前月と同じ）／公表2026年12月1日 |
| 統計局 統計FAQ 16A-Q01 | https://www.stat.go.jp/library/faq/faq16/faq16a01.html | 完全失業者の定義（仕事に就くことが可能・積極的に仕事を探していた）／完全失業率は労働力人口（15歳以上の就業者および完全失業者）に占める完全失業者の割合／季節調整値と原数値がある |
| JILPT 労働統計用語解説 | https://www.jil.go.jp/kokunai/statistics/yougo/d06.html | 完全失業者の3要件（仕事がなく少しもしなかった・すぐ就くことができる・求職活動をしていた） |
| NHK NEWS WEB 2026-12-01 08:36 | https://news.web.nhk/newsweb/na/nd-20261201de84089 | 「完全失業率 10月は2.4%で横ばい 総務省」（率の値が統計局と一致） |

## 制作物

| 種類 | パス | 状態 |
| --- | --- | --- |
| brief | `shorts/shitsugyoritsu_2026_10/brief.yaml` | `brief-check` エラーなし |
| 台本（標準JSON） | `shorts/shitsugyoritsu_2026_10/result.json` | `validate.py PASS`（WARN は Scene 1 の claim_ids 空と「人が確認する」の2件） |
| 描画用spec | `data/short_solo_shitsugyoritsu_2026_10.json` | `vid=assets/shitsugyoritsu_2026_10/fv/clipN.mp4`、`hook_card=False`、`cta=False`、`nolong=False`（末尾の登録案内を足さない） |
| 背景クリップ | `assets/shitsugyoritsu_2026_10/fv/clip1..7.mp4` | 544x960 / 24fps / 7.30秒。プロンプトは同フォルダの `prompts.json`（git追跡） |
| 書き出し | `out/short_solo_shitsugyoritsu_2026_10.mp4` | 1080x1920 / 30fps / 38.90秒 / 1167フレーム / 9,290,803バイト |

台本: 0〜3秒「失業率2.4%、数えたのはだれ？」→ 3〜8秒「探すのをやめた人は失業者に入らない」→ 定義→分母→分子にも分母にも入らない→「2.4%は探し続けた人の割合。働けない人の数ではありません」で終わる。39秒・7場面・末尾の定型挨拶と登録誘導なし。

## 背景（AI生成動画）の実際

| clip | 内容 | 確認 |
| --- | --- | --- |
| 1 | 朝の並木道をこちらへ歩く女性（後ろに通勤者） | **先頭フレーム（f00）に人物が写ることを確認**（`cache/_fvcheck/clip1_f00.png`）。看板の疑似文字は遠景・縮小で判読不能 |
| 2 | 背を向けて歩き去る人、手前に空のベンチ | 人物が写る。英国風の住宅街だがイメージとして許容 |
| 3 | 窓辺の机の白い封筒 | 文字なし |
| 4 | 暗い石に並ぶ三つの白い石 | 3つの石が並ぶ。文字なし |
| 5 | 二股の川が合流する俯瞰 | 文字・橋の看板なし |
| 6 | 夜、灯りの窓の外に立つ人のシルエット | 人物が写る。文字なし |
| 7 | 手前に一つの石、奥に石の山 | 文字なし |

生成は `scripts/freevideo_batch.py`（gitから復元。後述）で1本ずつ。実測は clip1 約26分（初回のモデル読み込みを含む）、clip3〜7 は各約5〜10分。7本を並べた撮影は `cache/_fvcheck/clip*_strip.png`。

## 確認したこと

- `ffprobe`: 1080x1920・30fps・1167フレーム・38.90秒・音声あり。
- 全編デコード: `ffmpeg -v error -i out/... -f null -` がエラーなし（終了コード0）。
- 音声: mean -17.1 dB / max -1.5 dB。BGMは `channel.toml` 既定の魔王魂ピアノ12（`mix()` が `bgm` 未指定時に既定曲を使う）。概要欄のクレジットに音声・音楽・背景AIの記載あり。
- 代表フレーム（0.2 / 1.5 / 5 / 11 / 17 / 19 / 23 / 26 / 29 / 31 / 35 / 37 / 38.2秒）を目視。場面ごとに背景が変わり、字幕・大見出し・出典パネルが重ならないことを確認（`cache/_fvcheck/out_*.png`）。
- 最後の場面は結論の一文で終わり、エンドカード・登録誘導・定型挨拶がないことをフレームで確認。

## 未確認（公開前に必要）

- **全編の聴取は未実施。** 読み・音切れ・ノイズ・BGMとのバランス・字幕との同期は、実際に耳で聞いて確認していない（機械検査のみ）。
- 連続再生での見え方（つなぎ目のちらつき、スロー変換の滑らかさ）は静止画の抜き取りだけで判断している。
- スマホ実機での可読性は未実施（ルール上、このプロジェクトでは実機確認を行わない運用）。
- 公開（アップロード・予約）は未実施。`containsSyntheticMedia` の設定はアップロード時に必要。

## 注意した点・つまずき

- リポジトリ内の `scripts/make_short2.py` は **`vid` を読まず `art` で描く**ため、最初の描画は全場面が同じ静止画になった（`cache/_superseded_bg/` に退避）。正しくは `ytcore.make_short2`（`scripts/build_shitsugyoritsu_2026_10.py` 経由）。
- `scripts/freevideo_api.py` と `scripts/freevideo_batch.py` は HEAD に無く、commit 2d0dff7 から復元した（`git show 2d0dff7:scripts/freevideo_batch.py`）。無いと `fv_clips.sh` も `solo_ship.py clips` も動かない。
- `freevideo_batch.py` の待ち時間（1800秒）は**待ち行列に並んでいる時間も含む**。1回の呼び出しで複数クリップを指定すると、後ろのクリップが「timeout」扱いになり、同じプロンプトが二重に積まれる。**1本ずつ呼ぶ**こと（重複は `/queue` に `{"delete":[<full prompt_id>]}` をPOSTして消す。8文字の短縮IDでは消えない）。
- 読み辞書: 「10月分」は既定で「ジュウガツワケ」と読まれたため `pron` に `10月分: ジュウガツブン` を追加した。**「労働力人口」をカタカナで辞書に入れると「ロウドウリヨク」と読まれ、りよくに聞こえた**（オーナー指摘）。カタカナ指定をやめて漢字のまま読ませる形に直し、kana が `アワセ'タ/ロオドオリョ'ク/ジンコオデ'_ス` になることを確認した。失業者などのカタカナ指定もアクセントが割れるため外した（辞書に残したのは `10月分` のみ）。
- 率は季節調整値であることを字幕（場面3）に出した。原数値と混同させない。
- 「仕事を探していない人は分母に入らない」は、FAQの労働力人口の定義から直接読み取れる範囲にとどめた。非労働力人口の人数・内訳、求職をやめた理由は扱っていない。
- 同日発表の有効求人倍率1.19倍（厚生労働省・別調査）は、混同を避けるため扱わない。

## 公開（2026-12-01 12:00 予約）

- YouTube に非公開でアップロードし、12:00（日本時間）の公開予約を入れた。動画ID `NvQgfAbBmgk`。台帳 `data/youtube_ids.json` に記録済み。概要欄は `upload/shitsugyoritsu_2026_10/description.txt`、字幕は `subtitles_ja.srt`（API で登録、captions ok）。
- **AI生成映像の申告**: `containsSyntheticMedia=True` を `videos().update(part='status')` で設定した（`schedule` の引数だけでは `None` のままだったため、後から単独で更新）。ただし `videos().list(part='status')` はこの項目を返さないので、**API側では読み戻せない**。Studio 画面での確認は未実施。
- アップロードと予約はシステムPython（`C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe`）で実行した。**`.venv` には `googleapiclient` が入っていない**（`ModuleNotFoundError`）。`yt_api.py` はシステムPythonで動かす。
