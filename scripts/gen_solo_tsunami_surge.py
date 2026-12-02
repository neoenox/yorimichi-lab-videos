"""単独Short: 津波と高潮はどう違う（solo_tsunami_surge）。
根拠は2026-11-30に確認した気象庁の解説。
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solo_spec import build, T, fv_prompts

SLUG = 'tsunami_surge'
JMA_TSUNAMI = 'https://www.jma.go.jp/jma/kishou/know/faq/faq26.html'
JMA_SURGE = 'https://www.jma.go.jp/jma/kishou/know/typhoon/4-1.html'
JMA_TIDE = 'https://www.data.jma.go.jp/kaiyou/db/tide/knowledge/tide/takashio.html'
JMA_WARNING = 'https://www.jma.go.jp/jma/kishou/know/bosai/warning_kind.html'
TITLE = '津波と高潮はどう違う？ 原因と測り方'
HEAD = '津波＝高潮？'
ANSWER = 'いいえ。原因も基準も違う'
TAGS = ['津波', '高潮', '気象庁', '台風', '地震', '防災', '気象', 'Shorts']

pron = {
    '津波': 'ツナミ', '高潮': 'タカシオ', '気象庁': 'キショウチョウ',
    '断層': 'ダンソウ', '潮位': 'チョウイ', '天文潮位': 'テンモンチョウイ',
    'ヘクトパスカル': 'ヘクトパスカル', 'センチ': 'センチ',
}

scenes = [
    dict(text='津波と高潮はどう違う？ いいえ。原因も基準も違います。',
         big='津波＝高潮？', sub='原因も基準も違う', src='気象庁',
         viz=T(2.6, [('問い', '同じ？'), ('答え', 'いいえ'), ('違い', '原因と基準')])),
    dict(text='気象庁によると、津波は海底下の地震で海水全体が動き、波として広がります。火山現象なども原因になります。津波注意報では、高いところへ上がり海岸から離れるよう呼びかけられます。',
         big='津波は海底の動き', sub='地震が多い', src='気象庁',
         viz=T(2.8, [('主な原因', '海底の地震'), ('ほか', '火山現象も'), ('動き', '海水全体')])),
    dict(text='高潮は台風や発達した低気圧で潮位が上がる現象。風が沖から海岸へ吹き寄せ、気圧が1ヘクトパスカル低いと海面は約1センチ上がります。風速が2倍になると上昇は4倍になるとも説明されています。',
         big='高潮は風と気圧', sub='吹き寄せと気圧', src='気象庁',
         viz=T(2.8, [('風', '吹き寄せ'), ('気圧', '1hPaで約1cm'), ('結果', '潮位上昇')])),
    dict(text='高さの基準も違います。津波は平常潮位との差、高潮は天文潮位との差。注意報の出し方も異なり、高潮は市町村ごと、津波は予報区ごとに発表されます。',
         big='基準も違う', sub='注意報も別', src='気象庁',
         viz=T(2.8, [('津波', '平常潮位との差'), ('高潮', '天文潮位との差'), ('注意報', '運用が別')])),
]

bg = ['海岸に立つ女性', '静かな海面', '波のイメージ', '潮位計のイメージ', '低い視線の堤防']

notes = (
    '■ 2026-11-30に気象庁の原文を確認して作った整理です。\n'
    '・津波: ' + JMA_TSUNAMI + '\n'
    '  「海底下で発生した地震の断層運動に伴い発生することが多い」「海底面の上下の変化は海水全体を動かし波として広がる」。\n'
    '・高潮: ' + JMA_SURGE + ' 、' + JMA_TIDE + '\n'
    '  「台風や発達した低気圧が通過するとき潮位が大きく上昇」「気圧が1hPa低いと海面は約1cm上昇」。\n'
    '・警報: ' + JMA_WARNING + '\n'
    '  津波と高潮は発表単位・基準が異なる。機器の違いを書かない（両者とも潮位観測を使う）。\n'
    '・使わなかったこと: 「津波は地震だけ」「高潮は台風だけ」「高潮は津波の一種」、具体的な被害統計、注意報の数値の断定。\n'
    '・背景はFreeVideoによるAI生成のイメージです。実在の人物や実際の災害ではありません。\n'
)

claims = [
    dict(id='c1', statement='津波は海底下の地震の断層運動に伴い発生することが多く、火山現象などもある',
         source_type='primary', source_url=JMA_TSUNAMI, evidence_note='2026-11-30に本文を確認'),
    dict(id='c2', statement='高潮は台風や発達した低気圧の通過時に潮位が上昇する現象',
         source_type='primary', source_url=JMA_SURGE, evidence_note='2026-11-30に本文を確認'),
    dict(id='c3', statement='気圧が1hPa低いと海面は約1cm上昇する',
         source_type='primary', source_url=JMA_TIDE, evidence_note='2026-11-30に本文を確認'),
    dict(id='c4', statement='津波と高潮は高さの基準や警報の運用が異なる',
         source_type='primary', source_url=JMA_WARNING, evidence_note='2026-11-30に本文を確認'),
]
needs_research = [
    '新体系の高潮情報の実発表例、高潮予報海岸の指定一覧は未確認。答えに影響しない: 制度の詳細は台本に出さない。',
    '両者を同じ尺度で比較した数値例は未確認。答えに影響しない: 原因と基準の違いだけを扱う。',
]

WOMAN_PROMPT = (
    'A woman in a simple raincoat standing on a quiet seawall path at dawn, '
    'calm sea and low breakwater behind her, no open sky above the frame, no signs, '
    'the camera slowly gliding closer, cinematic realistic look.'
)
FV = [
    WOMAN_PROMPT,
    'A calm sea surface at dawn with soft gray light, slow steady camera pan, no text.',
    'Gentle waves approaching a low breakwater, muted morning light, slow camera drift.',
    'A simple tide gauge-like post beside calm water, no markings or numbers, shallow depth of field.',
    'A low-angle view of a quiet seawall path with wet stones, the camera gliding slowly forward.',
]
CREDIT = (
    '・背景映像: FreeVideoによるAI生成のイメージです。実際の海岸や災害ではありません。\n'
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
    for i, ids in enumerate([['c4'], ['c1'], ['c2', 'c3'], ['c4']]):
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
