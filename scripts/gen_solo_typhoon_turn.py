"""単独Short: 台風はなぜ右へ曲がるのか（solo_typhoon_turn）。
根拠は2026-11-29に確認した気象庁の一次資料。
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solo_spec import build, T, fv_prompts

SLUG = 'typhoon_turn'
JMA_WHY = 'https://www.jma.go.jp/jma/kids/kids/faq/a4_03.html'
JMA_FORECAST = 'https://www.jma.go.jp/jma/kids/kids/faq/a4_25.html'
JMA_WHAT = 'https://www.jma.go.jp/jma/kishou/know/typhoon/1-1.html'
JMA_COURSE = 'https://www.jma.go.jp/jma/kishou/know/typhoon/1-4.html'
TITLE = '台風はなぜ右へ曲がる？ 上空の風で説明'
HEAD = '台風の進路、なぜ曲がる？'
ANSWER = '上空の風の流れが変わるから'
TAGS = ['台風', '気象庁', '天気', '偏西風', '太平洋高気圧', '気象', '雑学', 'Shorts']

pron = {
    '台風': 'タイフウ', '気象庁': 'キショウチョウ', '偏西風': 'ヘンセイフウ',
    '太平洋高気圧': 'タイヘイヨウコウキアツ', '放物線': 'ホウブツセン',
    '東風': 'トウフウ', '縁': 'フチ', '自転': 'ジテン',
}

scenes = [
    dict(text='台風はなぜ右へ曲がる？ 台風自身が曲がるのではなく、上空の風の流れが変わるためです。',
         big='台風の進路の謎', sub='曲がる理由は風', src='気象庁',
         viz=T(2.6, [('問い', 'なぜ右へ？'), ('答え', '風の流れ'), ('主体', '台風ではない')])),
    dict(text='気象庁によると、台風はほとんど上空の風に流されて動きます。東風なら西へ、太平洋高気圧の縁に沿って北上します。台風ごとに進路は異なります。',
         big='上空の風に流される', sub='西へ、そして北上', src='気象庁',
         viz=T(2.8, [('東風', '西へ'), ('高気圧の縁', '北上'), ('進路', '個別に異なる')])),
    dict(text='さらに偏西風に流されると、北東へ進むことが多くなります。曲がるのは、その場所の風の流れが変わっているからです。予測のときも、風の流れが手がかりです。',
         big='偏西風で北東へ', sub='風の変化が曲がり', src='気象庁',
         viz=T(2.8, [('偏西風', '北東へ'), ('変化', '風の流れ'), ('予測', '風の流れ')])),
    dict(text='自転の力が主な原因ではありません。9月以降は南海上から放物線を描くように日本付近を通ることが多いとされています。だから進路予測では、上空の風の流れを調べます。',
         big='自転は主因ではない', sub='9月以降は放物線', src='気象庁',
         viz=T(2.8, [('自転', '主因ではない'), ('9月以降', '放物線'), ('予測', '上空の風')])),
]

bg = ['雨風の中に立つ女性', '曇った空の広がり', '風に揺れる木々', '雨の窓と静かな室内', '低い視線の海辺の道']

notes = (
    '■ 2026-11-29に気象庁の一次資料を確認して作った整理です。\n'
    '・「台風を動かすのは何？」: ' + JMA_WHY + '\n'
    '  「ほとんど上空の風に流されて動くと考えてよいでしょう」。東風なら西へ、'
    '  太平洋高気圧のふちにそって北上、偏西風に流されて北東へ進むことが多くなる。\n'
    '  「急に向きが変わるのは、その場所から風の流れが変わっていることを示します」。\n'
    '・「台風とは」: ' + JMA_WHAT + '／「台風の発生、接近、上陸、経路」: ' + JMA_COURSE + '\n'
    '  9月以降は南海上から放物線を描くように日本付近を通ることが多い。\n'
    '・使わなかったこと: 「必ず右へ曲がる」という断定、コリオリの力を主因とする説明、'
    '  「副熱帯高気圧」という表記、時計回りに回る表現、個別台風の経路や数値。\n'
    '・言い過ぎを避けた点: 原文の「多くなります／一般的に」を保ち、「自転の力が主因」とは言わなかった。\n'
    '・未確認: 転向の厳密な定義・定量、個別台風の経路。答えに影響しない範囲。\n'
    '・背景はFreeVideoによるAI生成のイメージです。実際の台風や風景ではありません。\n'
)

claims = [
    dict(id='c1', statement='台風はほとんど上空の風に流されて動き、風の流れの変化で向きが変わる',
         source_type='primary', source_url=JMA_WHY, evidence_note='2026-11-29に気象庁の原文を開いて確認'),
    dict(id='c2', statement='東風なら西へ、太平洋高気圧のふちに沿って北上し、偏西風に流されると北東へ進むことが多い',
         source_type='primary', source_url=JMA_WHY, evidence_note='2026-11-29に本文を確認。「多くなる」の文型を維持'),
    dict(id='c3', statement='自転の力は上空の風が弱いときを除いて主要な力ではない',
         source_type='primary', source_url=JMA_WHY, evidence_note='2026-11-29に本文を確認'),
    dict(id='c4', statement='9月以降は南海上から放物線を描くように日本付近を通ることが多い',
         source_type='primary', source_url=JMA_COURSE, evidence_note='2026-11-29に本文を確認'),
    dict(id='c5', statement='台風の進路予測では上空の風の流れを調べる',
         source_type='primary', source_url=JMA_FORECAST, evidence_note='2026-11-29に気象庁の予測解説を確認'),
]
needs_research = [
    '台風の転向の厳密な定義と定量は未確認。答えに影響しない: 気象庁の「多くなります」という表現をそのまま使った。',
    '個別台風の経路・時事日付は未確認。答えに影響しない: 一般論だけを台本に使った。',
]

WOMAN_PROMPT = (
    'A woman in a light raincoat standing on a quiet coastal lane at dawn, wet pavement and low wooden walls behind her, '
    'no open sky in frame, wind moving her hair, calm expression, no signs, no poles, '
    'the camera slowly gliding closer, cinematic realistic look.'
)
FV = [
    WOMAN_PROMPT,
    'A wide overcast sky with soft layers of gray cloud moving slowly over a calm sea, steady camera pan.',
    'Tall grass and tree branches bending gently in the wind on an open hill, pale diffuse light, slow camera drift.',
    'Rain droplets on a quiet window with a blurred gray landscape beyond, shallow depth of field, the camera pushing in slowly.',
    'A low-angle view of a quiet coastal road with wet pale stones and no open sky, soft fog near the ground, the camera gliding forward.',
]
CREDIT = (
    '・背景映像: FreeVideoによるAI生成のイメージです。実際の台風や風景ではありません。\n'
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
    for i, ids in enumerate([['c1'], ['c1', 'c2'], ['c2'], ['c3', 'c4', 'c5']]):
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
