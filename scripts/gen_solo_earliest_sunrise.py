"""単独Short: 一番日の出が早い日は夏至ではない（solo_earliest_sunrise）。
根拠は2026-11-30に確認した国立天文台の暦Wiki／FAQ／東京の日出入表。
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solo_spec import build, T, fv_prompts

SLUG = 'earliest_sunrise'
WIKI = 'https://eco.mtk.nao.ac.jp/koyomi/wiki/C6FCA4CEBDD0C6FEA4EAA4C8C6EEC3E62FC6FEA4EAA4C8C6EEC3E62FC6FEA4EAA4CEB5A8C0E1CAD1B2BD.html'
FAQ = 'https://www.nao.ac.jp/faq/a0104.html'
NAO_REKI = 'https://eco.mtk.nao.ac.jp/koyomi/faq/24sekki.html'
TABLE26 = 'https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s1306.html'
TABLE27 = 'https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s1306.html'
TITLE = '一番日の出が早い日は夏至？ 東京の表で確かめる'
HEAD = '夏至が一番早い？'
ANSWER = 'いいえ。夏至の前、4時25分'
TAGS = ['日の出', '夏至', '国立天文台', '暦', '東京', '天文', '季節', '雑学', 'Shorts']

pron = {
    '日の出': 'ヒノデ', '夏至': 'ゲシ', '東京': 'トウキョウ', '南中': 'ナンチュウ',
    '暦Wiki': 'コヨミウィキ', '4時25分': 'ヨジニジュウゴフン', '4時26分': 'ヨジニジュウロクフン',
    '6月6日': 'ロクガツムイカ', '6月21日': 'ロクガツニジュウイチニチ',
}

scenes = [
    dict(text='日の出が一番早い日は夏至？ いいえ。東京では夏至の前、4時25分です。',
         big='夏至が一番早い？', sub='東京の表で4時25分', src='国立天文台',
         viz=T(2.6, [('問い', '夏至が一番早い？'), ('答え', 'いいえ'), ('数値', '4時25分')])),
    dict(text='国立天文台の東京の表では、6月6日から21日まで日の出は4時25分。夏至の翌日、22日は4時26分です。表は1分刻みなので、同じ値が続きます。',
         big='表では4時25分', sub='夏至の翌日は4時26分', src='国立天文台・日出入表',
         viz=T(2.8, [('6/6〜6/21', '4時25分'), ('夏至 6/21', '4時25分'), ('6/22', '4時26分')])),
    dict(text='暦Wikiは、日の出が最も早くなるのは夏至の前と書いています。国立天文台FAQは、1週間ほど前としています。',
         big='夏至の前が最早', sub='暦WikiとFAQ', src='国立天文台',
         viz=T(2.8, [('暦Wiki', '夏至の前'), ('FAQ', '1週間ほど前'), ('留保', '1日には断定しない')])),
    dict(text='理由は南中高度と南中時刻の2つ。南中高度は太陽の高さ、南中時刻は太陽が南を通る時刻です。夏至の前後は南中時刻の変化が目立ちます。表は1分刻みで、最早日を1日には特定できません。',
         big='南中時刻の変化', sub='1分刻みの表', src='国立天文台',
         viz=T(2.8, [('要因', '南中高度と時刻'), ('夏至付近', '時刻の変化'), ('留保', '分刻みの同値')])),
]

bg = ['夏の早朝に立つ女性', '東京の夏の空', '窓辺の朝光', '静かな水辺の夜明け', '低い視線の街路']

notes = (
    '■ 2026-11-30に国立天文台の原文を確認して作った整理です。\n'
    '・暦Wiki「日の出入りの季節変化」: ' + WIKI + '\n'
    '  「日の出が最も早くなるのは夏至の前」「南中高度の変化の影響が小さくなり、南中時刻の変化の影響が大きい」。\n'
    '・FAQ 質問1-4: ' + FAQ + '\n'
    '  「日本では、日の出がもっとも早い日は、夏至より1週間ほど早く」「日本中どこでもほぼ同様」。\n'
    '・暦要項: ' + NAO_REKI + '。2026年・2027年とも夏至は6月21日。\n'
    '・日出入表: ' + TABLE26 + ' 、' + TABLE27 + '\n'
    '  東京の日の出は6/6〜6/21が4時25分、6/22が4時26分（1分刻み、両年とも同値）。\n'
    '・使わなかったこと: 既出の winter_sunrise（最も遅い日の出）・earliest_sunset（最も早い日の入り）の数値、秒単位の断定、他地点。\n'
    '・背景はFreeVideoによるAI生成のイメージです。実在の人物や実際の風景ではありません。\n'
)

claims = [
    dict(id='c1', statement='東京の日の出は2026年6月6日から21日まで4時25分',
         source_type='primary', source_url=TABLE26, evidence_note='2026-11-30に原表を開いて確認'),
    dict(id='c2', statement='東京の日の出は夏至の翌日6月22日が4時26分',
         source_type='primary', source_url=TABLE26, evidence_note='2026-11-30に原表を開いて確認'),
    dict(id='c3', statement='暦Wikiは日の出が最も早くなるのは夏至の前としている',
         source_type='primary', source_url=WIKI, evidence_note='2026-11-30に本文を確認'),
    dict(id='c4', statement='国立天文台FAQは日本の日の出が最も早い日が夏至より1週間ほど前としている',
         source_type='primary', source_url=FAQ, evidence_note='2026-11-30に本文を確認'),
    dict(id='c5', statement='2026年と2027年の夏至は6月21日',
         source_type='primary', source_url=NAO_REKI, evidence_note='2026-11-30に暦要項を確認'),
]
needs_research = [
    '秒単位の真の最早日は未確認（表が1分刻みで同値）。答えに影響しない: 夏至の前という範囲で提示した。',
    '他地点・他年の実測は未確認。答えに影響しない: 東京の2026年・2027年の表だけを根拠にした。',
]

WOMAN_PROMPT = (
    'A woman in a simple light summer coat standing in front of a plain blank wall at dawn, '
    'quiet empty stone path at her feet, no sky in frame, no street furniture, no signs, no poles, '
    'calm expression, the camera slowly gliding closer, cinematic realistic look.'
)
FV = [
    WOMAN_PROMPT,
    'A pale summer dawn sky above a quiet city skyline, pale blue fading into warm gold, slow steady camera tilt.',
    'Sunlight moving slowly across a plain windowsill in early summer, shallow depth of field, the camera gliding sideways.',
    'A calm city canal at dawn with still water reflecting soft gold light, slow gentle pan across the water.',
    'A low-angle view of a quiet summer street with soft long shadows on pale pavement, the camera gliding slowly forward.',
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
    for i, ids in enumerate([['c1', 'c5'], ['c1', 'c2', 'c5'], ['c3', 'c4'], ['c1', 'c3']]):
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
