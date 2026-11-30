# 人物あり／なし比較Shortsの制作記録（2026-11-27）

目的: 冒頭1〜2秒に人物を出すと、Shortsの「視聴を継続（Stayed to watch）率」が上がるかを傾向見る実験。対象は `solo_sakoku`（人物あり）と `solo_hinoeuma`（人物なし）。設計・仮説・投稿枠は [`20261127_shorts_competitor_survey.md`](20261127_shorts_competitor_survey.md) の「検証中の仮説」を参照。別題材なので題材差と人物差は完全には分離できない。

## 事前確認

`AGENTS.md`、`docs/VIDEO_CREATION_PRECHECK.md` 全文、`docs/KNOWHOW.md`、`docs/SOLO_SHORT_PROCEDURE.md`、`shorts-standard/README.md` / `PROMPT.md` を確認済み。手順ゲートは `python scripts/procedure_gate.py check` が通った状態で作業開始（`PROCEDURE_ACK_SKIP` 不使用）。

適用した制作上の要点: 冒頭0〜3秒に問い＋結論を言葉で先出し（結論カード画像は禁止）、25〜30秒で図を切り替える、根拠と演出を分ける、確認した範囲と未確認を分けて報告する。

## 出典の再照合と台本修正

- Wikipedia「丙午」REST HTML（`https://ja.wikipedia.org/api/rest_v1/page/html/%E4%B8%99%E5%8D%88`、2026-11-27取得）の原文は「1966年（昭和41年）の出生率は前年に比べて25％下がった」「出生数は136万974人」。旧台本の「出生数が約25%減」は指標の取り違えだった。
- 修正後: 「1966年の出生数は約136万人、出生率は前年比25%減。当時の不況の影響もあるとされます」。比較図の1965年約182万人／1966年約136万人はそのまま。
- 尺を50〜58秒に収めるため、出典を落とさず narr を圧縮。VOICEVOX実測は `solo_sakoku` 49.7秒、`solo_hinoeuma` 53.2秒。
- 両本に `tags`（各8語）を明示。欠落すると `solo_ship.py` が直前の長尺 `43_bukka`（物価）のタグを引き継ぐ既知の罠を回避した。
- 台本生成は `scripts/gen_solo_experiment_person.py` に集約。既存の `gen_solo_sakoku.py` / `gen_solo_hinoeuma.py` / `solo_spec.py` は変更していない。

## 描画で見つかった問題と対処

1. **背景が静止画になる**: ローカルの `scripts/make_short2.py:117` は `sc.get('art') or spec['art']` しか見ず、`sc['vid']` を無視する。最初のビルドの接触シートでは両本とも同じ `assets/tohoku/bg_one.png` が表示され、人物あり／なしの差が消えた。共有コア `ytcore/make_short2.py:292-298` は `vid` を再生するので、`scripts/build_solo_experiment_person.py` から ytcore を直接呼ぶ方式に変更した。最初の成果物は破棄して再描画。
2. **末尾カードに登録誘導が残る**: `spec` の `cta: false` はナレーション側にしか効かず、`ytcore/make_short2.py:104` が `nolong` の終了カードへ「チャンネル登録」を描画する。ビルダー内で `inspect.getsource → exec` により当該行だけをプロセス内で `pass` に差し替え（共有ファイルは変更しない）。
3. **`channel.toml` が欠落**: ytcore は import 時に `ROOT/channel.toml` を要求するが、この作業ツリーには無かった。git履歴（`235411d`）から同じ内容を復元した。

## 確認できた範囲

- `channel.toml` 復元後、ytcore経由で両本を再描画（`scripts/build_solo_experiment_person.py`）。
- `solo_sakoku` の冒頭フレームに霧の海岸道を歩く人物、`solo_hinoeuma` の冒頭フレームに焚き火（人物なし）を確認。
- 出典指标・タグ・`hook_card=false` / `cta=false` を spec で確認。

## 未確認・保留

- 連続再生、ナレーション全編の実聴、字幕同期の実聴、スマホ実機の可読性とUI被り。
- `sakoku` の出典原文は2026-11-10確認の記録のみで、今回は再照合していない。

## 外部レビュー（2026-11-27）

- 台本レビュー（手順書 2b、 ChatGPT / Gemini）：初回は両本とも「修正必要」。Wikipedia原文を照合して採用できる点（指標の取り違え、1850年別題刊行・写本40種の文脈、2026年9月分速報への更新、末尾ナレーションとclaimsの明示）を修正し、spec・生成器・台本テキストへ反映した。2巡目のChatGPTは「大筋は成立」としつつ、1853/1858/明治以降の一次史料不在、写本40種の算定根拠、出典がWikipediaに偏る点を依然「修正必要」とした。Geminiも同様に二次資料への依存を指摘。年次・数値はWikipedia原文と一致しており、一次史料の未確認は `needs_research` 相当として記録済み。
- 動画レビュー（手順書 7-2、Muse）：取得できていない。bsk の `upload` は `Not allowed`、ページ内 `DataTransfer` 経由の File 設定も input.files が 0 のまま反映されず、session も一度 `session_window_closed` で終了した。新しい session でも添付手段が見つからない。**「公開可」は確認できていない**。
- 上記により、この時点では手順書 7-2 の必須ゲートを満たしていない。アップロード・予約はしていない。

## 未確認・保留（更新）

- Muse の「公開可」（必須ゲート）。ユーザーが手動で添付して確認するか、手順ゲートの扱いを判断する必要がある。
- 一次史料（1853年・1858年の幕府文書、写本40種の根拠、東京大学史料）の裏取り。二次資料のまま公開する場合は未確認として明記する。
- 連続再生、ナレーション全編の実聴、字幕同期の実聴、スマホ実機の可読性とUI被り。
- 投稿・予約後の継続率の実測（12/1・12/2の公開後）。
