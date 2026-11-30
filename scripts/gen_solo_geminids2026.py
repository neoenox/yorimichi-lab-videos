"""単独Short：2026年12月14日のふたご座流星群（solo_geminids2026）。

根拠は国立天文台の次の3ページを 2026-11-28 に curl で取得して原文を確認した。
- ほしぞら情報2026年12月「ふたご座流星群が極大」: 極大12月14日23時頃、14日の月は21時頃に沈む、
  14日21時頃35〜40個、15日0〜2時頃およそ60個、明け方40〜55個、13日夜〜14日明け方は30〜35個。
- 同「東京の星空・カレンダー・惑星」: 12月14日の項（見頃・1時間に60個程度・絶好の条件）。
- 「ふたご座流星群」解説: 三大流星群、出現期間12月4日〜20日、極大12月14日頃、極大時ZHR150、
  母天体はフェートン（3200 Phaethon）と考えられている。

既存の gen_solo_*.py / solo_spec.py は書き換えない。数値はすべて東京付近・空の暗い場所の予想値。
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from solo_spec import build, T, fv_prompts

import procedure_gate
procedure_gate.require()

SLUG = 'geminids2026'
NL = chr(10)
TAGS = ['ふたご座流星群', '流星群', '国立天文台', '天文', '12月', '流れ星', '雑学', 'Shorts']

GEM = 'https://www.nao.ac.jp/astro/sky/2026/12-topics02.html'
CAL = 'https://www.nao.ac.jp/astro/sky/2026/12.html'
BASE = 'https://www.nao.ac.jp/astro/basic/geminid.html'

CLAIMS = [
    dict(id='c1', statement='2026年のふたご座流星群は12月14日23時頃に極大となることが予想されている',
         source_type='primary', source_url=GEM,
         evidence_note='2026-11-28に本文を取得して確認。「12月14日23時頃に極大となることが予想されます」。極大日時はIMOの予報をもとに掲載（同ページの12月カレンダー注記）。'),
    dict(id='c2', statement='14日の夜の月は21時頃までに沈み、それ以降は月明かりの影響がない',
         source_type='primary', source_url=GEM,
         evidence_note='2026-11-28に確認。「14日の夜の月は21時頃までに沈みますので、それ以降は月明かりの影響も全くなくなり、絶好の条件で観察できそうです」。'),
    dict(id='c3', statement='空の暗い場所では14日21時頃に1時間あたり35〜40個、15日0時から2時頃におよそ60個の流星が見込まれる',
         source_type='primary', source_url=GEM,
         evidence_note='2026-11-28に確認。「14日21時頃にはすでに1時間あたり35個から40個程」「15日0時から2時頃です。この時間帯には1時間あたりおよそ60個」（東京付近の場合、と明記）。'),
    dict(id='c4', statement='明け方にかけては1時間あたり40〜55個、13日夜から14日明け方は30〜35個の予想である',
         source_type='primary', source_url=GEM,
         evidence_note='2026-11-28に確認。「明け方にかけて1時間あたり40個から55個」「14日0時から4時頃にかけて、1時間に30個から35個程度」。'),
    dict(id='c5', statement='ふたご座流星群は三大流星群のひとつで、出現期間は12月4日〜20日頃、極大は12月14日頃、極大時のZHRは150',
         source_type='primary', source_url=BASE,
         evidence_note='2026-11-28に確認。表に「12月4日 - 12月20日」「12月14日頃」「150」「60」。「三大流星群のひとつです」。'),
    dict(id='c6', statement='母天体はフェートン（3200 Phaethon）だと考えられている',
         source_type='primary', source_url=BASE,
         evidence_note='2026-11-28に確認。「母天体は、フェートン（3200 Phaethon、ファエトンとも呼ばれる）だと言われています」。'),
    dict(id='c7', statement='街明かりの中や極大期でない場合は、見える流星数が数分の1以下になる',
         source_type='primary', source_url=BASE,
         evidence_note='2026-11-28に確認。「街明かりの中や、極大期ではない場合には、数分の1以下となります」。'),
    dict(id='c8', statement='放射点は午後9時頃から好条件になり、深夜2時頃にはほぼ天頂に位置する',
         source_type='primary', source_url=BASE,
         evidence_note='2026-11-28に確認。「午後9時頃からが好条件となります。深夜の2時頃には、放射点がほぼ天頂に位置する」。'),
]
CLAIM_IDS = [['c1', 'c2'], ['c5', 'c6'], ['c3', 'c8'], ['c4', 'c7']]

NEEDS = [
    '流星数の予想は東京付近・空の暗い場所での値で、全国・各地点の値ではない。答えに影響しない: 画面とナレーションで「空の暗い場所なら」「東京付近の予想」と限定している。',
    '天候・光害・観察者の慣れで実際に見える数は変わる。答えに影響しない: 見える個数を保証せず、出典の予想値をそのまま示している。',
    '極大の時刻と、その場所で最も多く見える時刻は一致しない（国立天文台の注記）。答えに影響しない: 極大23時と見頃0〜2時を分けて示している。',
    '母天体フェートンのダスト放出機構は研究中で、断定できない。答えに影響しない: 「と考えられている」と文献の文型を保っている。',
    '2026年12月14日の実際の天気は確認していない。答えに影響しない: 台本は見える個数を保証せず、出典の予想値と観察の条件だけを述べている。',
]

pron = {
    '流星群': 'リュウセイグン', '極大': 'キョクダイ', '放射点': 'ホウシャテン',
    '三大流星群': 'サンダイリュウセイグン', 'しぶんぎ座': 'シブンギザ',
    'ペルセウス座': 'ペルセウスザ', '小惑星': 'ショウワクセイ',
    '絶好': 'ゼッコウ', '数分の1': 'スウブンノイチ', '天頂': 'テンチョウ',
    '出現': 'シュツゲン', '母天体': 'ボテンタイ',
}

scenes = [
    dict(text='12月14日の23時、ふたご座流星群が極大を迎えます。今年は月が21時頃に沈み、条件は絶好です。',
         big='12月14日23時が極大', sub='月は21時頃に沈む', src='国立天文台 ほしぞら情報',
         viz=T(2.6, [('極大', '12月14日 23時頃'), ('月の入り', '21時頃'), ('見頃', '15日 0〜2時')])),
    dict(text='ふたご座流星群は、しぶんぎ座・ペルセウス座と並ぶ三大流星群のひとつ。出現は12月4日から20日ごろで、母天体は小惑星フェートンと考えられています。',
         big='母天体は小惑星', sub='三大流星群のひとつ', src='国立天文台 流星群解説',
         viz=T(2.8, [('三大', 'ふたご座・しぶんぎ座・ペルセウス座'), ('母天体', '小惑星フェートン'), ('出現', '12月4日〜20日')])),
    dict(text='空の暗い場所なら、15日の0時から2時頃に、1時間およそ60個。放射点が高くなるほど、多く見えます。',
         big='1時間に約60個', sub='東京付近・暗い空の予想', src='国立天文台 ほしぞら情報',
         viz=dict(type='compare', l_label='14日21時頃', l_val='35〜40個', r_label='15日0〜2時', r_val='約60個')),
    dict(text='街の明かりの下では、数分の1に減ります。明け方は40個から55個の予想です。外で15分、空を広く見て、防寒も忘れずに。',
         big='街中では数分の1', sub='目が慣れるまで15分', src='国立天文台 流星群解説',
         viz=T(2.8, [('暗い空', '約60個/時'), ('街中', '数分の1以下'), ('慣れるまで', '15分ほど')])),
]

bg_plan = [
    '夜の草原に立つ女性が、上を見上げる。息が白い（人物はAI生成のイメージ）。',
    '暗い夜空に、流星が次々と流れる広い星空。',
    'ふたご座のあたりの星空がゆっくり昇る。放射点を意識した構図。',
    '街の明かりが地平線ににじむ夜の屋上から見上げた空。星は少ない。',
]

notes = NL.join([
    '■ 2026-11-28に国立天文台のページを取得して原文を確認した整理です。数値は東京付近・空の暗い場所の予想です。',
    '・ほしぞら情報2026年12月「ふたご座流星群が極大」: ' + GEM,
    '   原文「12月14日23時頃に極大となることが予想されます」「14日の夜の月は21時頃までに沈みます」「14日21時頃にはすでに1時間あたり35個から40個程」「15日0時から2時頃です。この時間帯には1時間あたりおよそ60個」「明け方にかけて1時間あたり40個から55個」「12月13日夜から14日明け方…30個から35個程度」。',
    '・東京の星空・カレンダー（2026年12月）: ' + CAL,
    '   14日の項「23時頃、ふたご座流星群が極大（見頃は14日深夜から15日未明。1時間に60個程度。月明かりがなく、極大時刻も良いため、絶好の条件）」。',
    '・ふたご座流星群（解説）: ' + BASE,
    '   原文「三大流星群のひとつ」「出現期間 12月4日 - 12月20日」「極大 12月14日頃」「極大時のZHR 150」「母天体は、フェートン（3200 Phaethon…）だと言われています」「街明かりの中や、極大期ではない場合には、数分の1以下」「午後9時頃からが好条件」「深夜の2時頃には、放射点がほぼ天頂」。',
    '・使った事実: 極大日時、月の入り、時間帯ごとの予想個数、三大流星群、出現期間、母天体、街中での減少、放射点の高さと個数の関係。',
    '・使わなかった事実: ZHR150、DESTINY+計画、13日夜の予想、明け方の40〜55個（画面の情報量を絞るため）。',
    '・言い過ぎを避けた点: 見える個数を保証しない。「空の暗い場所なら」「東京付近の予想」と限定し、極大時刻と最も多く見える時間帯を分けて示した。母天体は「と考えられている」の文型を保った。',
    '・未確認: 2026年12月14日の天気、各地点の実際の見え方、観察者の慣れによる差。',
    '・人物はAI生成のイメージで実在の人物ではない。',
    '',
])

CREDIT = NL.join([
    '・背景映像：FreeVideo(MiniMax H3)によるAI生成映像。イメージです。実際の星空の映像ではありません',
    '・人物はAI生成のイメージで実在の人物ではない',
    '・図・表：自作',
])

PERSON_PROMPT = (
    'A woman seen from behind, standing small in a vast dark field, silhouetted against a starry night sky, '
    'no visible clothing details, calm stillness, her breath faint in the cold air, '
    'deep blue sky full of stars above a low dark horizon, camera slowly tilting upward past her to the sky, cinematic realistic look.'
)

FV = [
    'A wide dark night sky over an empty field, many faint meteors streaking across the stars, deep blue and black tones, slow steady camera, cinematic realistic look.',
    'The night sky around the constellation Gemini slowly rising above a dark horizon, dense stars, faint meteors, gentle time-lapse feel, cinematic realistic look.',
    'A city rooftop at night, warm street glow along the horizon, only a few bright stars visible above, slow pan across the sky, cinematic realistic look.',
]

NOBODY = (' Cinematic realistic look, no people, no hands, no text, no letters, no characters, '
          'no labels, no markings, no logos, no buildings, no modern objects.')


def finalize_spec(slug):
    """生成済み spec に根拠テーブルと描画オプションを足す（solo_spec.py は変更しない）。"""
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
    spec['end_text_plain'] = '出典は、説明欄にまとめています。'
    spec['scenes'][-1]['text'] = spec['end_text_plain']
    path.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + NL, encoding='utf8')


if __name__ == '__main__':
    build(SLUG,
          '【2026年12月14日】ふたご座流星群が極大 1時間に約60個の条件',
          '12月14日23時が極大',
          '極大は12月14日23時頃、見頃は15日未明',
          pron, scenes, bg_plan, notes,
          bg_note='・動画内の図(比較)は自作です。背景の映像は FreeVideo(MiniMax H3)によるAI生成で、イメージです。実際の星空の映像ではありません。' + NL,
          credit=CREDIT)
    finalize_spec(SLUG)
    # 1場面だけ人物を置く。4場面ぶんのクリップを clip1..clip4 に振り直す。
    prompts = [dict(name='clip1', sec=7, text=PERSON_PROMPT)]
    prompts += [dict(name=f'clip{i + 2}', sec=7, text=x + NOBODY) for i, x in enumerate(FV)]
    p = R / 'assets' / SLUG / 'fv' / 'prompts.json'
    p.write_text(json.dumps(prompts, ensure_ascii=False, indent=1) + NL, encoding='utf8')
    print('ok', SLUG, 'prompts', len(prompts))
