"""単独Short：完全失業率2.4%の数え方（solo slug: shitsugyoritsu_2026_10）。

台本は shorts/shitsugyoritsu_2026_10/result.json（制作標準の形式検査 PASS 済み）から作る。
背景は FreeVideo（MiniMax H3）のAI生成動画 assets/shitsugyoritsu_2026_10/fv/clip1..7.mp4。
末尾に定型のエンドカードを置かず、結論を言い切って終わる（hook_card=False / cta=False / nolong=False）。
出典は 2026-12-01 に取得して確認した次のページ。
- 総務省 報道発表（令和8年12月1日）: https://www.soumu.go.jp/menu_news/s-news/01toukei04_01000309.html
- 統計局 労働力調査（基本集計）2026年10月分: https://www.stat.go.jp/data/roudou/sokuhou/tsuki/index.html
- 統計局 統計FAQ 16A-Q01: https://www.stat.go.jp/library/faq/faq16/faq16a01.html
"""
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
SLUG = 'shitsugyoritsu_2026_10'
NL = chr(10)

SRC_MAIN = '総務省統計局 労働力調査'
SRC_FAQ = '統計局 統計FAQ'

# result.json（制作標準）の場面順に対応させる。src は画面上の出典ラベル、viz は自作の図（無い場面は省略）。
SCENES = [
    dict(src='', claim_ids=['c_rate']),
    dict(src=SRC_FAQ, claim_ids=['c_def', 'c_excluded']),
    dict(src=SRC_MAIN, claim_ids=['c_rate']),
    dict(src=SRC_FAQ, claim_ids=['c_def'], viz=dict(type='timeline', gap=1.0, events=[
        ('条件1', '仕事がなく、少しもしていない'),
        ('条件2', 'すぐに働くことができる'),
        ('条件3', '仕事を探す活動をしていた'),
    ])),
    dict(src=SRC_FAQ, claim_ids=['c_denominator']),
    dict(src=SRC_FAQ, claim_ids=['c_denominator', 'c_excluded']),
    dict(src=SRC_FAQ, claim_ids=['c_def', 'c_denominator']),
]

# 根拠テーブル（scripts/check_short_evidence.py のゲート）。台本 JSON の claims と同じ内容。
CLAIMS = [
    dict(id='c_rate',
         statement='2026年12月1日に公表された労働力調査（2026年10月分）で、完全失業率（季節調整値）は2.4%で前月と同じ。完全失業者数は169万人（前年同月比14万人減）、就業者数は6900万人（同35万人増）。',
         source_type='primary',
         source_url='https://www.stat.go.jp/data/roudou/sokuhou/tsuki/index.html',
         evidence_note='2026年12月1日に統計局「労働力調査（基本集計）2026年10月分結果」を取得し、ポイント欄の3数値と公表日を確認。率は同日のNHK報道とも一致。'),
    dict(id='c_def',
         statement='完全失業者とは、調査期間中に収入を伴う仕事を少しもしなかった15歳以上の者のうち、仕事に就くことが可能で、かつ、ハローワークに申し込むなどして積極的に仕事を探していた者。',
         source_type='primary',
         source_url='https://www.stat.go.jp/library/faq/faq16/faq16a01.html',
         evidence_note='統計局 統計FAQ 16A-Q01（最終更新 令和8年7月31日）を2026年12月1日に取得し、定義を確認。JILPTの3要件とも一致。'),
    dict(id='c_denominator',
         statement='完全失業率は労働力人口に占める完全失業者の割合で、労働力人口は15歳以上の就業者および完全失業者。季節調整値と原数値がある。',
         source_type='primary',
         source_url='https://www.stat.go.jp/library/faq/faq16/faq16a01.html',
         evidence_note='同FAQの「完全失業率とは、労働力人口（15歳以上の就業者及び完全失業者）に占める完全失業者の割合」を確認。分母の構成はこの記述の範囲で扱う。'),
    dict(id='c_excluded',
         statement='仕事を探していない人は就業者にも完全失業者にも当たらないため、労働力人口（率の分母）に含まれない。',
         source_type='primary',
         source_url='https://www.stat.go.jp/library/faq/faq16/faq16a01.html',
         evidence_note='同FAQの労働力人口の定義（就業者＋完全失業者）と完全失業者の要件から直接読み取れる範囲。非労働力人口の人数は扱わない。'),
]

NEEDS = [
    '労働力調査は標本調査による推計で誤差がある。個々の値の誤差幅は示していない。答えに影響しない: 率も人数も「推計値」として出典どおりに示し、断定を強めていない。',
    '非労働力人口の人数・内訳と、求職をやめた理由は未取得。答えに影響しない: 動画は定義と分母の範囲だけを述べ、件数や理由には触れていない。',
    '季節調整値と原数値で値が異なる点は、原数値を画面に出していない。答えに影響しない: 字幕に「季節調整値」と明記し、原数値と混同させていない。',
]

# 読み辞書。VOICEVOX は漢字のままで正しく読めるので、既定の読みが崩れる語だけを入れる。
# 2026-12-01 の実測（audio_query の kana を比較）:
#   ・カタカナで「ロウドウリョクジンコウ」と渡すと ロウドウリヨクジ'ンコオ になる（りよく に聞こえる）
#   ・ひらがな「ろうどうりょくじんこう」は リョク になるが、前の語とつながって アワセタ'ロオ/ドオ… になる
#   ・漢字のままなら アワセ'タ/ロオドオリョ'ク/ジンコオデ'_ス で自然
#   ・カタカナの「シツギョウシャ」等はアクセントが不自然に割れる（シ'ツギョオ/シャ'）ので入れない
#   ・「10月分」だけは既定が ジュウガツ ワケ になるため必要
PRON = {
    '10月分': 'ジュウガツブン',
}

NOTES = NL.join([
    '■ 2026年12月1日に総務省・統計局のページを取得して原文を確認した整理です。',
    '・労働力調査（基本集計）2026年（令和8年）10月分（2026年12月1日公表）: https://www.stat.go.jp/data/roudou/sokuhou/tsuki/index.html',
    '   就業者数6900万人（前年同月比35万人増）、完全失業者数169万人（同14万人減）、完全失業率（季節調整値）2.4%（前月と同じ）。',
    '・総務省 報道発表（令和8年12月1日）: https://www.soumu.go.jp/menu_news/s-news/01toukei04_01000309.html',
    '・統計局 統計FAQ 16A-Q01「完全失業者数及び完全失業率」: https://www.stat.go.jp/library/faq/faq16/faq16a01.html',
    '   完全失業者＝仕事に就くことが可能で、ハローワークに申し込むなど積極的に仕事を探していた者。完全失業率＝労働力人口（15歳以上の就業者および完全失業者）に占める完全失業者の割合。季節調整値と原数値がある。',
    '・言い過ぎを避けた点: 率は季節調整値であることを画面に出した。失業率の高低は評価していない。',
    '・扱わなかった点: 非労働力人口の人数・内訳、求職をやめた理由、有効求人倍率（厚生労働省の別調査）。',
    '・未確認: 労働力調査は標本調査による推計で誤差がある。個々の値の誤差幅は本動画では示していない。',
    '',
])

CREDIT = NL.join([
    '・背景映像：FreeVideo(MiniMax H3)によるAI生成映像。イメージです。実際の風景・人物の映像ではありません',
    '・人物はAI生成のイメージで実在の人物ではない',
    '・図・表：自作',
])


def main():
    data = json.loads((R / 'shorts' / SLUG / 'result.json').read_text(encoding='utf8'))
    assert len(data['scenes']) == len(SCENES), 'SCENES の数が台本と違います'
    sc = []
    for i, (s, extra) in enumerate(zip(data['scenes'], SCENES)):
        cap = s['caption']
        d = dict(
            text=s['narration'],
            big=cap[0],
            sub=cap[1] if len(cap) > 1 else '',
            vid=f'assets/{SLUG}/fv/clip{i + 1}.mp4',
            dim=0.7,
            claim_ids=extra['claim_ids'],
        )
        if extra.get('src'):
            d['src'] = extra['src']
        if extra.get('viz'):
            d['viz'] = extra['viz']
        if i:
            d['col'] = 'white'
        sc.append(d)

    spec = dict(
        title=data['title'],
        head='失業率2.4%の数え方',
        hook=data['hook'],
        answer='仕事を探すのをやめた人は、失業者に入りません',
        pron=f'data/{SLUG}_pron.json',
        art='assets/tohoku/bg_one.png',   # 全場面が vid なので描画には使わない（ffprobe 事故防止の保険）
        notes=NOTES,
        credit=CREDIT,
        hook_card=False,
        cta=False,
        nolong=False,   # True にすると末尾に定型の登録案内が足されるため False
        nolink=True,
        tags=['完全失業率', '労働力調査', '総務省', '統計', '雇用', '雑学', 'Shorts'],
        claims=CLAIMS,
        needs_research=NEEDS,
        scenes=sc,
    )

    (R / 'data' / f'{SLUG}_pron.json').write_text(json.dumps(PRON, ensure_ascii=False), encoding='utf8')
    out = R / 'data' / f'short_solo_{SLUG}.json'
    out.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + NL, encoding='utf8')
    print('wrote', out, len(sc), 'scenes')


if __name__ == '__main__':
    main()
