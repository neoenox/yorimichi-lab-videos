"""単独Short: 一番日の入りが早い日は冬至ではない（solo_earliest_sunset）。
根拠は2026-11-29に確認した国立天文台の暦Wiki／FAQ／東京の日出入表。
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solo_spec import build, T, fv_prompts

SLUG = 'earliest_sunset'
WIKI = 'https://eco.mtk.nao.ac.jp/koyomi/wiki/C6FCA4CEBDD0C6FEA4EAA4C8C6EEC3E62FC6FCA4CEBDD0C6FEA4EAA4CEB5A8C0E1CAD1B2BD.html'
FAQ = 'https://www.nao.ac.jp/faq/a0104.html'
NOV26 = 'https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s1311.html'
DEC26 = 'https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s1312.html'
JAN27 = 'https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s1301.html'
TITLE = '一番日の入りが早い日は冬至？ 東京の表で確かめる'
HEAD = '日の入り、冬至が一番早い？'
ANSWER = 'いいえ。冬至の前、16時28分'
TAGS = ['日の入り', '冬至', '国立天文台', '暦', '東京', '天文', '季節', '雑学', 'Shorts']

pron = {
    '日の入り': 'ヒノイリ', '冬至': 'トウジ', '南中': 'ナンチュウ', '東京': 'トウキョウ',
    '暦Wiki': 'コヨミウィキ', '16時28分': 'ジュウロクジニジュウハップン',
    '16時32分': 'ジュウロクジサンジュウニフン', '16時37分': 'ジュウロクジサンジュウナナフン',
    '17時7分': 'ジュウナナジナナフン',
}

scenes = [
    dict(text='日の入りが一番早いのは冬至？ いいえ。東京では冬至の前、16時28分です。',
         big='冬至が一番早い？', sub='東京の表で確認', src='国立天文台',
         viz=T(2.6, [('問い', '冬至が一番早い？'), ('答え', 'いいえ'), ('数値', '16時28分')])),
    dict(text='国立天文台の表では、2026年11月29日から12月13日まで日の入りは16時28分。冬至の12月22日は16時32分です。',
         big='表では16時28分', sub='冬至は16時32分', src='国立天文台・日出入表',
         viz=T(2.8, [('2026/11/29〜12/13', '16時28分'), ('冬至 12/22', '16時32分'), ('差', '4分')])),
    dict(text='南中高度の変化が小さく、南中時刻の変化が目立つため。暦Wikiは冬至の10日前後、国立天文台FAQは半月ほど前とします。',
         big='南中時刻の影響', sub='10日前後／半月ほど前', src='暦Wiki・FAQ',
         viz=T(2.8, [('理由', '南中時刻の変化'), ('暦Wiki', '10日前後'), ('FAQ', '半月ほど前')])),
    dict(text='冬至の後は遅くなり、12月31日は16時37分、2027年1月31日は17時7分。表は1分刻みで、最も早い日を1日には言い切れません。',
         big='冬至の後は遅い', sub='1分刻みの表', src='国立天文台・日出入表',
         viz=T(2.8, [('2026/12/31', '16時37分'), ('2027/1/31', '17時7分'), ('留保', '1日には断定しない')])),
]

bg = ['冬の早朝に立つ女性', '東京の冬の夕空', '窓辺の光と影', '静かな水辺の夕暮れ', '影の長い冬の道']

notes = (
    '■ 2026-11-29に国立天文台の原文を確認して作った整理です。\n'
    '・暦Wiki「日の出入りの季節変化」: ' + WIKI + '\n'
    '  「冬至や夏至がピークになりません」「冬至十日前：日の入りが最も早くなるのは冬至の10日前くらいになります」。\n'
    '・FAQ 質問1-4: ' + FAQ + '\n'
    '  「日の入がもっとも早い日は冬至の前」「冬至の半月ほど前になります」「日本中どこでもほぼ同様」。\n'
    '・日出入表（東京）: 2026年11月 ' + NOV26 + '、2026年12月 ' + DEC26 + '、2027年1月 ' + JAN27 + '\n'
    '  11/29・11/30・12/13 が16時28分、冬至12/22が16時32分、12/31が16時37分、2027/1/31が17時07分。\n'
    '・使わなかったこと: 日の出の時刻（既出の winter_sunrise と重複）、夏至側、方位角、大気屈折、秒値。\n'
    '・言い過ぎを避けた点: 表が1分刻みなので最も早い日を1日には断定せず、11/29〜12/13という範囲で書いた。\n'
    '・未確認: 秒単位の真の最小日、他年・他地点。結論の「冬至の前・16時28分」には影響しない。\n'
    '・背景はFreeVideoによるAI生成のイメージです。実在の人物や実際の風景ではありません。\n'
)

claims = [
    dict(id='c1', statement='2026年12月13日の東京の日の入りは16時28分',
         source_type='primary', source_url=DEC26, evidence_note='2026-11-29に12月表を開いて確認'),
    dict(id='c2', statement='2026年冬至の12月22日、東京の日の入りは16時32分',
         source_type='primary', source_url=DEC26, evidence_note='2026-11-29に12月表を開いて確認'),
    dict(id='c3', statement='冬至付近では南中高度の変化が小さく、南中時刻の変化が相対的に大きい',
         source_type='primary', source_url=WIKI, evidence_note='2026-11-29に本文を開き、理由の記述を確認'),
    dict(id='c4', statement='暦Wikiは冬至の10日前くらい、FAQは半月ほど前としている',
         source_type='primary', source_url=FAQ, evidence_note='2026-11-29に両方の原文を開き、表現の違いをそのまま併記'),
    dict(id='c5', statement='2026年11月29日と30日の東京の日の入りも16時28分',
         source_type='primary', source_url=NOV26, evidence_note='2026-11-29に11月表を開いて確認'),
    dict(id='c6', statement='2026年12月31日の東京の日の入りは16時37分',
         source_type='primary', source_url=DEC26, evidence_note='2026-11-29に12月表を開いて確認'),
    dict(id='c7', statement='2027年1月31日の東京の日の入りは17時07分',
         source_type='primary', source_url=JAN27, evidence_note='2026-11-29に1月表を開いて確認'),
]
needs_research = [
    '表が1分刻みのため、秒単位で最も早い日を1日特定することは未確認。答えに影響しない: 同じ値が続く期間として提示した。',
    '他年・他地点の実測は未確認。答えに影響しない: 東京の2026年／2027年の表だけを根拠にした。',
]

WOMAN_PROMPT = (
    'A woman in a simple dark coat standing at a quiet Tokyo street corner at early winter dusk, '
    'warm amber light on low rooftops behind her, calm thoughtful expression, '
    'the camera slowly gliding closer, cinematic realistic look.'
)
FV = [
    WOMAN_PROMPT,
    'A winter twilight sky over a quiet city skyline, amber light fading into deep blue above low rooftops, slow steady camera tilt.',
    'A soft band of light moving slowly across a plain windowsill in late autumn, shallow depth of field, the camera gliding sideways.',
    'A calm city canal at early winter dusk with still water reflecting pale orange sky, slow gentle pan across the water.',
    'A quiet winter street at dusk with long soft shadows on pale pavement, low angle framing, the camera gliding slowly forward.',
]
CREDIT = (
    '・背景映像: FreeVideoによるAI生成のイメージです。実際の東京の風景ではありません。\n'
    '・人物: AI生成のイメージで実在の人物ではありません。\n'
    '・図・表: 自作'
)


def finalize_spec():
    path = R / 'data' / f'short_solo_{SLUG}.json'
    spec = json.loads(path.read_text(encoding='utf8'))
    spec['hook_card'] = False
    spec['cta'] = False
    spec['tags'] = list(TAGS)
    spec['claims'] = claims
    spec['needs_research'] = needs_research
    spec['credit'] = CREDIT
    for i, ids in enumerate([['c1', 'c2'], ['c1', 'c2', 'c5'], ['c3', 'c4'], ['c6', 'c7']]):
        spec['scenes'][i]['claim_ids'] = ids
    spec['scenes'][-1]['vid'] = f'assets/{SLUG}/fv/clip5.mp4'
    path.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n', encoding='utf8')


if __name__ == '__main__':
    build(SLUG, TITLE, HEAD, ANSWER, pron, scenes, bg, notes)
    finalize_spec()
    fv_prompts(SLUG, FV)
    p = R / 'assets' / SLUG / 'fv' / 'prompts.json'
    prompts = json.loads(p.read_text(encoding='utf8'))
    prompts[0]['text'] = WOMAN_PROMPT
    p.write_text(json.dumps(prompts, ensure_ascii=False, indent=1) + '\n', encoding='utf8')
    print('ok', SLUG, 'narration=', sum(len(s['text']) for s in scenes), 'chars')
