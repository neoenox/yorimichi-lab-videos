"""単独Short: 台風の目はなぜ静か（solo_typhoon_eye）。
根拠は2026-11-30に確認した気象庁の解説。進路ではなく構造を扱う。
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solo_spec import build, T, fv_prompts

SLUG = 'typhoon_eye'
JMA_FAQ1 = 'https://www.jma.go.jp/jma/kids/kids/faq/a4_24.html'
JMA_FAQ2 = 'https://www.jma.go.jp/jma/kids/kids/faq/a4_09.html'
JMA_STRUCT = 'https://www.jma.go.jp/jma/kishou/know/typhoon/2-1.html'
TITLE = '台風の目はなぜ静か？ 風が中心まで入らない'
HEAD = '目の中は静かな？'
ANSWER = '風が中心まで吹き込めないから'
TAGS = ['台風', '台風の目', '気象庁', '天気', '災害', '気象', '雑学', 'Shorts']

pron = {
    '台風': 'タイフウ', '気象庁': 'キショウチョウ', '遠心力': 'エンシンリョク',
    '眼': 'メ', '眼壁': 'メヘキ', '吹き返し': 'フキカエシ',
}

scenes = [
    dict(text='台風の目はなぜ静か？ 風が中心まで吹き込めないからです。',
         big='目の中は静かな？', sub='風が入り込めない', src='気象庁',
         viz=T(2.6, [('問い', '目が静かな理由'), ('答え', '風が入らない'), ('対象', '台風の構造')])),
    dict(text='気象庁によると、台風の風は中心に近づくほど速く、外へ引っ張られる力が強くなります。風は台風全体を反時計回りに回ります。すると中心へ風が入り込めない部分ができます。',
         big='速く回る風の力', sub='中心へ入り込めない', src='気象庁',
         viz=T(2.8, [('中心付近', '風が速い'), ('遠心力', '外へ引っ張る'), ('結果', '入り込めない')])),
    dict(text='それが台風の目。中心のごく近くは比較的風が弱く、上昇気流もないため雲が少ないとされます。',
         big='それが台風の目', sub='比較的風が弱い', src='気象庁',
         viz=T(2.8, [('目', '風が弱い'), ('雲', '少ない'), ('留保', '無風ではない')])),
    dict(text='しかし目の周りは最も風が強い領域。目が通過した後は、向きが反対の強い風が吹き返します。気象庁は「つかの間の平穏」と警告しています。油断せず、風向きと風の強い変化に注意してください。',
         big='周りは暴風', sub='通過後も油断禁止', src='気象庁',
         viz=T(2.8, [('目の周り', '最も強い'), ('通過後', '風が吹き返す'), ('表現', 'つかの間')])),
]

bg = ['雨合羽の女性', '暗い雲の広がり', '渦を巻く雲', '静かな中心のイメージ', '雨の街路']

notes = (
    '■ 2026-11-30に気象庁の原文を確認して作った整理です。\n'
    '・' + JMA_FAQ1 + '\n'
    '  「中心に近づいて速くなるほど外側へ引っ張られる力（遠心力）が強く働き、中心に向かって風が吹き込めなくなる部分ができます」。\n'
    '・' + JMA_FAQ2 + '\n'
    '  目まで風が吹き込めず、上昇気流もないため雲が少ない旨の記述を確認。\n'
    '・' + JMA_STRUCT + '\n'
    '  「中心のごく近傍は眼で比較的風が弱い。しかし周辺は最も風の強い領域」「つかの間の平穏」。\n'
    '・使わなかったこと: 進路・太平洋高気圧・偏西風（既出 typhoon_turn と重複）、無風・必ず晴れ・台風が去ったという断定、数値例。\n'
    '・背景はFreeVideoによるAI生成のイメージです。実在の人物や実際の台風ではありません。\n'
)

claims = [
    dict(id='c1', statement='台風の風は中心に近づくほど速く、遠心力で中心へ吹き込めない部分ができる',
         source_type='primary', source_url=JMA_FAQ1, evidence_note='2026-11-30に本文を確認'),
    dict(id='c2', statement='台風の目は比較的風が弱く雲が少ない',
         source_type='primary', source_url=JMA_FAQ2, evidence_note='2026-11-30に本文を確認'),
    dict(id='c3', statement='目の周辺は最も風が強い領域',
         source_type='primary', source_url=JMA_STRUCT, evidence_note='2026-11-30に本文を確認'),
    dict(id='c4', statement='目の通過後は向きが反対の強い風が吹き返す',
         source_type='primary', source_url=JMA_STRUCT, evidence_note='2026-11-30に本文を確認'),
]
needs_research = [
    '目の直径・風速の数値、目ができる条件は未確認。答えに影響しない: 一般論だけを台本に使った。',
    '「眼壁」の気象庁公式定義は未確認。答えに影響しない: 「目の周り」と平易に表現した。',
]

WOMAN_PROMPT = (
    'A woman in a light raincoat standing on a quiet covered walkway during a distant storm, '
    'wet pavement and plain wooden walls behind her, no open sky, calm expression, '
    'no signs, no poles, the camera slowly gliding closer, cinematic realistic look.'
)
FV = [
    WOMAN_PROMPT,
    'Dark layered storm clouds over a calm sea, slow steady camera pan, no text.',
    'Swirling cloud bands seen from a distance above the ocean, muted light, slow camera drift.',
    'A quiet calm center suggested by still water and soft light, low angle, no people.',
    'A rain-soaked quiet street with plain walls and wet stones, the camera gliding slowly forward.',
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
    for i, ids in enumerate([['c1'], ['c1'], ['c2'], ['c3', 'c4']]):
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
