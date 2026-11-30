"""単独Short: 秋分の日は毎年9月23日ではない（solo_autumn_equinox）。
根拠は2026-11-29に確認した国立天文台の暦要項2024〜2027と解説。
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solo_spec import build, T, fv_prompts

SLUG = 'autumn_equinox'
Y2024 = 'https://eco.mtk.nao.ac.jp/koyomi/yoko/2024/rekiyou242.html'
Y2025 = 'https://eco.mtk.nao.ac.jp/koyomi/yoko/2025/rekiyou252.html'
Y2026 = 'https://eco.mtk.nao.ac.jp/koyomi/yoko/2026/rekiyou262.html'
Y2027 = 'https://eco.mtk.nao.ac.jp/koyomi/yoko/2027/rekiyou272.html'
HOLIDAY = 'https://eco.mtk.nao.ac.jp/koyomi/faq/holiday.html'
SEKKI = 'https://eco.mtk.nao.ac.jp/koyomi/faq/24sekki.html'
TOPICS = 'https://eco.mtk.nao.ac.jp/koyomi/topics/html/topics2012_2.html'
TITLE = '秋分の日は毎年9月23日？ 暦要項で確かめる'
HEAD = '秋分の日、23日固定？'
ANSWER = 'いいえ。2024年は9月22日でした'
TAGS = ['秋分の日', '暦要項', '国立天文台', '二十四節気', '暦', '季節', '天文', 'Shorts']

pron = {
    '秋分': 'シュウブン', '暦要項': 'レキヨウコウ', '太陽黄経': 'タイヨウコウケイ',
    '180度': 'ヒャクハチジュウド', '中央標準時': 'チュウオウヒョウジュンジ',
    '21時': 'ニジュウイチジ', '44分': 'ヨンジュウヨンフン', '15時2分': 'ジュウゴジニフン',
    '9時5分': 'クジゴフン', '3時19分': 'サンジジュウキュウフン', '祝日法': 'シュクジツホウ',
}

scenes = [
    dict(text='秋分の日は毎年9月23日？ いいえ。2024年は9月22日でした。',
         big='23日固定ではない', sub='2024年は9月22日', src='国立天文台',
         viz=T(2.6, [('問い', '毎年23日？'), ('答え', 'いいえ'), ('2024年', '9月22日')])),
    dict(text='暦要項では、2024年の秋分は9月22日21時、44分。2025年は9月23日3時19分、2026年は9月23日9時5分です。',
         big='暦要項の日付', sub='2024は22日、以降は23日', src='暦要項2024〜2026',
         viz=T(2.8, [('2024', '9月22日 21:44'), ('2025', '9月23日 3:19'), ('2026', '9月23日 9:05')])),
    dict(text='祝日法には日付が書かれていません。太陽黄経が180度になる瞬間を含む日が秋分の日で、前年2月の暦要項で発表されます。',
         big='太陽の位置で決定', sub='前年2月に発表', src='国立天文台',
         viz=T(2.8, [('根拠', '太陽黄経180度'), ('決定', '瞬間を含む日'), ('発表', '前年2月')])),
    dict(text='2027年も9月23日、15時2分。ただし2012年は9月22日で、年によって変わります。2028年以降は確認していません。',
         big='年によって変動', sub='2028年以降は未確認', src='暦要項2027・トピックス',
         viz=T(2.8, [('2027', '9月23日 15:02'), ('2012', '9月22日'), ('留保', '2028以降は未確認')])),
]

bg = ['秋の早朝に立つ女性', '静かな秋日の公園', '空白の暦の紙面', '木々の間を通る光', '落ち葉の小道']

notes = (
    '■ 2026-11-29に国立天文台の原文を確認して作った整理です。\n'
    '・暦要項: ' + Y2024 + ' 、' + Y2025 + ' 、' + Y2026 + ' 、' + Y2027 + '\n'
    '  2024年「秋分 180度 9月22日 21時44分」、2025年「9月23日 3時19分」、'
    '  2026年「9月23日 9時05分」、2027年「9月23日 15時02分」（中央標準時）。\n'
    '・「国民の祝日」: ' + HOLIDAY + '\n'
    '  「具体的な日付が記されておりません」「太陽の位置によって天文学的に定め、前年2月の最初の官報に掲載される暦要項で発表」。\n'
    '・「二十四節気」: ' + SEKKI + '。秋分は太陽黄経が180度となる瞬間。\n'
    '・トピックス: ' + TOPICS + '。2012年が9月22日、1979年が9月24日。\n'
    '・使わなかったこと: 2028年以降の特定日付、彼岸・振替休日、章動の数値、春分・夏至・冬至。\n'
    '・言い過ぎを避けた点: 2026年と2027年はどちらも23日なので、「毎年変わる」とは言わず、2024年との差を示した。\n'
    '・未確認: 内閣府の祝日法原文、1979年・1896年の当時資料。答えに影響しない範囲。\n'
    '・背景はFreeVideoによるAI生成のイメージです。実在の人物や風景ではありません。\n'
)

claims = [
    dict(id='c1', statement='2024年の秋分は9月22日21時44分（中央標準時）',
         source_type='primary', source_url=Y2024, evidence_note='2026-11-29に暦要項の原文を開いて確認'),
    dict(id='c2a', statement='2025年の秋分は9月23日', source_type='primary', source_url=Y2025,
         evidence_note='2026-11-29に暦要項の原文を開いて確認'),
    dict(id='c2b', statement='2026年の秋分は9月23日', source_type='primary', source_url=Y2026,
         evidence_note='2026-11-29に暦要項の原文を開いて確認'),
    dict(id='c2c', statement='2027年の秋分は9月23日', source_type='primary', source_url=Y2027,
         evidence_note='2026-11-29に暦要項の原文を開いて確認'),
    dict(id='c3', statement='祝日法に日付はなく、太陽黄経180度の瞬間を含む日が秋分の日で前年2月の暦要項で発表される',
         source_type='primary', source_url=HOLIDAY, evidence_note='2026-11-29に解説本文を確認'),
    dict(id='c4', statement='2012年の秋分は9月22日だった',
         source_type='primary', source_url=TOPICS, evidence_note='2026-11-29にトピックスの本文を確認'),
]
needs_research = [
    '内閣府の祝日法原文は未確認。答えに影響しない: 国立天文台の解説にある「日付が記されていない」を用いた。',
    '2028年以降の暦要項は未発表のため日付を書かない。答えに影響しない: 確認済みの年だけを提示した。',
]

WOMAN_PROMPT = (
    'A woman in a simple light coat standing on a stone path in a quiet autumn park at dawn, '
    'fallen leaves around her feet, warm low light through bare trees, calm expression, '
    'framing cropped below the rooftops with no open sky, no signs, the camera slowly gliding closer, cinematic realistic look.'
)
FV = [
    WOMAN_PROMPT,
    'A quiet autumn park at dawn with pale golden leaves on the ground, thin mist among trees, slow steady camera pan.',
    'A blank sheet of old paper on a dark wooden desk with soft side light, a gentle shadow moving across it, the camera slowly pushing in.',
    'Soft morning light passing through autumn branches and falling on plain earth, shallow depth of field, the camera tilting gently upward.',
    'A low-angle view of a stone path covered with fallen leaves, morning fog near the ground, no open sky, the camera gliding slowly forward.',
]
CREDIT = (
    '・背景映像: FreeVideoによるAI生成のイメージです。実際の風景ではありません。\n'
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
    for i, ids in enumerate([['c1'], ['c1', 'c2a', 'c2b'], ['c3'], ['c2c', 'c4']]):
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
