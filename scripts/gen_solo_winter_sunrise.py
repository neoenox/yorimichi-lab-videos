"""単独Short：冬至が一年で一番日の出が遅い日ではない（solo_winter_sunrise）。

根拠は国立天文台暦計算室の次を 2026-11-28 に実際に開いて確認した。
- 暦Wiki「日の出入りの季節変化」: 冬至がピークにならず、日の出が最も遅くなるのは冬至の後。
- 令和8年(2026)暦要項「二十四節気および雑節」: 冬至270度 12月22日5時50分（中央標準時）。
- 日の出入り＠東京 2026年12月 / 2027年1月: 東京・日本標準時の日の出時刻。
- 国立天文台FAQ 質問1-4: 日本では日の出が最も遅い日は冬至の半月ほど後。

既存の gen_solo_*.py / solo_spec.py は書き換えない。日付・時刻はすべて東京・日本標準時。
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from solo_spec import build, T, fv_prompts

import procedure_gate
procedure_gate.require()

# solo_spec.build は渡した slug を short_solo_ と assets/ にそのまま使う。
# 目的の data/short_solo_winter_sunrise.json を作るため 'winter_sunrise' を渡す。
SLUG = 'winter_sunrise'
TAGS = ['冬至', '日の出', '国立天文台', '暦', '日本標準時', '天文', '雑学', 'Shorts']

WIKI = 'https://eco.mtk.nao.ac.jp/koyomi/wiki/C6FCA4CEBDD0C6FEA4EAA4C8C6EEC3E62FC6FCA4CEBDD0C6FEA4EAA4CEB5A8C0E1CAD1B2BD.html'
REKI = 'https://eco.mtk.nao.ac.jp/koyomi/yoko/2026/rekiyou262.html'
DEC = 'https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s1312.html'
JAN = 'https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s1301.html'
FAQ = 'https://www.nao.ac.jp/faq/a0104.html'

CLAIMS = [
    dict(id='c1', statement='2026年の冬至は12月22日5時50分（中央標準時）である',
         source_type='primary', source_url=REKI,
         evidence_note='2026-11-28にHTML本文を開いて確認。「冬至270度12月22日5時50分」と記載。'),
    dict(id='c2', statement='東京・日本標準時の2026年12月22日の日の出は6時47分、前日21日は6時46分である',
         source_type='primary', source_url=DEC,
         evidence_note='2026-11-28に本文を開いて確認。表の22日=6:47、21日=6:46。標準時UT+9hと明記。'),
    dict(id='c3', statement='2026年12月29日から31日の東京の日の出は6時50分である',
         source_type='primary', source_url=DEC,
         evidence_note='2026-11-28に本文を開いて確認。表の29日・30日・31日はいずれも6:50。'),
    dict(id='c4', statement='2027年1月2日から13日の東京の日の出は6時51分で、確認した期間で最も遅い',
         source_type='primary', source_url=JAN,
         evidence_note='2026-11-28に本文を開いて確認。2日〜13日が6:51、1日と14日は6:50。'),
    dict(id='c5', statement='冬至や夏至がピークにならず、日の出が最も遅くなるのは冬至の後である',
         source_type='primary', source_url=WIKI,
         evidence_note='2026-11-28に本文を開いて確認。「冬至や夏至がピークになりません」「日の出が最も遅くなるのは冬至の後」。'),
    dict(id='c6', statement='12月下旬から1月上旬には日の出時刻が長期にわたってほとんど変わらない',
         source_type='primary', source_url=WIKI,
         evidence_note='2026-11-28に本文を開いて確認。「12月下旬から1月上旬には、日の出時刻が長期にわたってほとんど変わらない時期が続きます」。'),
    dict(id='c7', statement='日本では日の出が最も遅い日は冬至の半月ほど後になる',
         source_type='primary', source_url=FAQ,
         evidence_note='2026-11-28に本文を開いて確認。「日の出がもっとも遅い日は冬至の半月ほど後」と記載。'),
]
CLAIM_IDS = [['c4', 'c5', 'c6', 'c7'], ['c1', 'c2'], ['c2', 'c3', 'c4'], ['c5', 'c6']]

NEEDS = [
    '日本全国・全年の日の出を日単位で網羅したわけではない。答えに影響しない: 東京の2026年12月〜2027年1月の計算値と同台の一般的な説明だけを使い、「冬至当日ではない」ことに限定している。',
    '日の出時刻は1分単位の掲載値で、実際に見える時刻は地平線の高さや大気の状態で変わる。答えに影響しない: 同じ出典・同じ地点の掲載時刻だけを比較し、体感や1分未満の差は述べていない。',
    '2027年1月14日以降や別の年の最遅日は確認していない。答えに影響しない: 結論は確認した期間の最遅が1月上旬であることと、冬至がピークではないことだけを述べている。',
]

pron = {
    '冬至': 'トウジ', '南中': 'ナンチュウ', '真南': 'マミナミ',
    '暦': 'コヨミ', '日本標準時': 'ニホンヒョウジュンジ',
}

scenes = [
    dict(text='冬至が一年で一番日の出の遅い日？ 答えは、ちがいます。東京・日本標準時で最も遅いのは、冬至の後の1月上旬です。',
         big='冬至が最遅ではない', sub='東京・日本標準時の日出', src='国立天文台 暦Wiki',
         viz=T(2.6, [('問い', '冬至が最遅？'), ('答え', 'いいえ'), ('最遅', '1月上旬')])),
    dict(text='国立天文台の暦では、2026年の冬至は12月22日。東京の日の出は午前6時47分。前日は6時46分でした。',
         big='冬至は12月22日', sub='東京の日の出 6:47', src='国立天文台 暦要項・日出入',
         viz=T(2.8, [('冬至', '2026年12月22日'), ('当日', '6:47'), ('前日', '6:46')])),
    dict(text='その後、日の出はゆっくり遅くなります。12月29日から1月1日は6時50分。1月2日から13日は6時51分で、冬至より4分遅い時刻です。',
         big='最遅は1月上旬', sub='1月2〜13日は6:51', src='国立天文台 日出入2027',
         viz=T(3.0, [('12/29〜1/1', '6:50'), ('1/2〜1/13', '6:51'), ('冬至', '6:47')])),
    dict(text='理由は、太陽の高さの変化だけではありません。冬至の頃は、太陽が真南を通る南中時刻が日ごとに遅くなります。だから12月下旬から1月上旬、日の出はほぼ変わらないのです。',
         big='南中時刻がずれる', sub='暦Wikiの説明', src='国立天文台 暦Wiki',
         viz=T(2.8, [('高さ', '冬至で最低'), ('南中時刻', '日ごとに遅い'), ('重なる', '日出が遅い')])),
]

bg_plan = [
    '冬の早朝、空が明るくなり始める街並みの角に静かに立つ女性。息が白く、静かな表情（人物はAI生成のイメージ）。',
    '冬の低い太陽が海の地平線からゆっくり上がる早朝の海岸。',
    '冬の早朝の空が青から淡い金へ変わっていく様子。',
    '静かな冬の明け方の空と地平線。ゆっくり明るくなる。',
]

notes = (
    '■ 2026-11-28に国立天文台暦計算室のページを実際に開いて確認した整理です。日付・時刻はすべて東京・日本標準時です。\n'
    f'・暦Wiki「日の出入りの季節変化」: {WIKI}\n'
    '   原文「冬至や夏至がピークになりません」「日の出が最も遅くなるのは冬至の後」「12月下旬から1月上旬には、日の出時刻が長期にわたってほとんど変わらない」。\n'
    f'・令和8年(2026)暦要項: {REKI}\n'
    '   原文「冬至270度12月22日5時50分」（中央標準時）。\n'
    f'・日の出入り＠東京 2026年12月: {DEC}\n'
    '   12月21日6:46、冬至の12月22日6:47、12月29日〜31日6:50。地点は緯度35.6581°・経度139.7414°、標準時UT+9h。\n'
    f'・日の出入り＠東京 2027年1月: {JAN}\n'
    '   1月1日6:50、1月2日〜13日6:51、1月14日6:50。\n'
    f'・国立天文台FAQ 質問1-4: {FAQ}\n'
    '   原文「日の出がもっとも遅い日は冬至の半月ほど後」。\n'
    '・使った事実: 上記の冬至の日付・各日の日の出時刻・冬至がピークにならないこと・南中時刻の変化。\n'
    '・使わなかった事実: 日の入りの最も早い日、夏至側のピーク、月齢・方位の数値。\n'
    '・言い過ぎを避けた点: 1分単位の掲載値なので「最も遅い日は1月2日」と1日には断定せず、1月2日〜13日という期間で示した。'
    '全国の最遅日や別の年には言及しない。\n'
    '・未確認: 2027年1月14日以降、他の年・他の地点の最遅日。答えには影響しない。\n'
    '・人物はAI生成のイメージで実在の人物ではない。\n'
)

CREDIT = (
    '・背景映像：FreeVideo(MiniMax H3)によるAI生成映像。イメージです。実際の東京の風景ではありません\n'
    '・人物はAI生成のイメージで実在の人物ではない\n'
    '・図・表：自作'
)

def finalize_spec(slug):
    """生成済み spec に根拠テーブルと描画オプションを足す（既存スクリプトは変更しない）。"""
    path = R / 'data' / f'short_solo_{slug}.json'
    spec = json.loads(path.read_text(encoding='utf8'))
    spec['hook_card'] = False
    spec['cta'] = False
    spec['tags'] = list(TAGS)
    spec['claims'] = CLAIMS
    spec['needs_research'] = NEEDS
    for i, ids in enumerate(CLAIM_IDS):
        spec['scenes'][i]['claim_ids'] = ids
    spec['credit'] = CREDIT
    spec['scenes'][-1]['text'] = '出典は、説明欄にまとめています。'
    spec['scenes'][-1]['vid'] = f'assets/{slug}/fv/clip5.mp4'
    path.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n', encoding='utf8')


# 最初の場面だけ、冬の早朝に立つ人間の女性を正面に置く。否定形は使わない。
PERSON_PROMPT = (
    'A woman in a simple winter coat standing quietly at a city street corner at winter dawn, '
    'her breath visible in the cold air, calm thoughtful expression, '
    'pale blue sky beginning to glow warm above quiet low buildings and an empty road, '
    'soft morning light on her face, camera slowly gliding closer, cinematic realistic look.'
)

FV = [
    PERSON_PROMPT,
    'A winter morning sky gradually brightening from deep blue to warm amber, thin clouds, slow steady camera tilt.',
    'The rooftops of quiet low wooden houses at winter dawn, pale tiled roofs and empty narrow lanes under a deep blue winter sky, the camera slowly panning across the rooftops, no power lines.',
    'A silent winter horizon just before sunrise, a flat sea line beneath a deep blue sky fading to pale amber, thin clouds, the camera slowly tilting upward.',
    'A quiet stone-paved lane at clear winter midday between plain blank earthen walls, the sun high overhead, short shadows on the pale stones, the camera close to the ground gliding slowly forward, clear empty sky above.',
]

if __name__ == '__main__':
    build(SLUG,
          '冬至が一番日の出が遅い日ではない？ 東京の時刻で確かめる',
          '冬至が最も遅い日？',
          '最も遅いのは冬至の後、1月上旬',
          pron, scenes, bg_plan, notes)
    finalize_spec(SLUG)
    fv_prompts(SLUG, FV)
    p = R / 'assets' / SLUG / 'fv' / 'prompts.json'
    prompts = json.loads(p.read_text(encoding='utf8'))
    prompts[0]['text'] = PERSON_PROMPT
    p.write_text(json.dumps(prompts, ensure_ascii=False, indent=1) + '\n', encoding='utf8')
    print('ok', SLUG, '人物入りプロンプトを1番目に設定')
