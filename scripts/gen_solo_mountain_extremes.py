"""単独Short：日本一高い山と低い山の定義（描画用ID solo_mountain_extremes）。

根拠は国土地理院の3資料、徳島市公式、大潟村公式。いずれも2026年11月28日に原文を確認。
既存の gen_solo_*.py / solo_spec.py は書き換えない。build() は既存シグネチャの位置引数だけで呼び、
tags / hook_card / cta / claims / needs_research / claim_ids は生成后的に spec へ設定する。
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solo_spec import build, T, fv_prompts

SLUG = 'mountain_extremes'   # build() / fv_prompts() には裸の slug を渡す
W_GSI = '国土地理院'
W_MIX = '国土地理院・徳島市'

WOMAN_PROMPT = (
    'A woman in a simple light coat standing on a quiet mountain ridge at dawn, '
    'calm expression and relaxed posture, layered mountain ranges fading into soft morning haze behind her, '
    'gentle wind moving her hair, the camera slowly drifting closer.'
)

pron = {
    '富士山': 'フジサン', '剣ヶ峯': 'ケンガミネ', '弁天山': 'ベンテンヤマ',
    '大潟富士': 'オオガタフジ', '三角点': 'サンカクテン', '水準測量': 'スイジュンソクリョウ',
    '標高': 'ヒョウコウ', '国土地理院': 'コクドチリイン', '徳島市': 'トクシマシ',
    '秋田県': 'アキタケン', '築山': 'ツキヤマ', '海抜': 'カイバツ',
    '大正15年': 'タイショウジュウゴネン', '日本一': 'ニホンイチ',
}

scenes = [
    dict(text='日本一高い山と低い山、どう決める？ 答えは、高いのは富士山3776メートル、低いのは自然の山で弁天山6.1メートル。',
         big='高低の定義は？', sub='高い3776m・低い6.1m', src=W_MIX,
         viz=T(2.5, [('高い', '富士山 3776m'), ('低い', '弁天山 6.1m'), ('条件', '自然の山')])),
    dict(text='富士山の3776メートルは、大正15年の水準測量で決まりました。国土地理院の1003山の一覧でも、富士山（剣ヶ峯）3776メートルで載っています。',
         big='3776mは1926年', sub='水準測量と1003山の一覧', src=W_GSI,
         viz=T(2.7, [('1926年', '標高3776mと決定'), ('一覧', '富士山＜剣ヶ峯＞'), ('標高値', '3,776m（測定点）')])),
    dict(text='2024年12月の発表で、二等三角点の標高成果が5センチメートル上がりました。でも山頂の最高地点は3776メートルのままです。',
         big='三角点は5cm高い', sub='3776mは変更なし', src='国土地理院（2024年）',
         viz=dict(type='compare', l_label='三角点（旧）', l_val='3775.51m',
                  r_label='三角点（新）', r_val='3775.56m')),
    dict(text='低い山は徳島市の弁天山。地形図に記された自然の山として6.1メートルで日本一低いとされます。大潟富士は海抜0メートルの人工の山です。',
         big='自然の山で6.1m', sub='大潟富士は築山', src=W_MIX,
         viz=T(2.7, [('自然の山', '弁天山 6.1m'), ('地形図', '国土地理院発行'), ('築山', '大潟富士 海抜0m')])),
]

bg = [
    '山並みを背景に、夜明けの稜線に立つ女性（AI生成のイメージ）',
    '雪をいただく火山の山頂付近と、雲海と遠くの稜線',
    '岩と草の生えた静かな山頂、開けた空と遠い山並み',
    '平坦な干拓地から緩やかに盛り上がる低い丘と、遠くの山並み',
]

notes = (
    '■ 2026年11月28日に、国土地理院の3資料、徳島市公式ページ、大潟村公式ページを開いて原文を確認して作った整理です。\n'
    '・高い山：国土地理院「標高－富士山の高さ－」(https://www.gsi.go.jp/common/000222935.pdf)に「現在の標高3,776mと決まったのは、大正15年（1926）のこと」とあります。'
    '同院「日本の主な山岳標高一覧（1003山）」(https://www.gsi.go.jp/KOKUJYOHO/MOUNTAIN/1003zan20260331.pdf、令和8年3月31日)の該当行は「富士山＜剣ヶ峯＞ 3,776 測定点 山梨県 静岡県」。\n'
    '・三角点：国土地理院の2024年12月24日付報道発表(https://www.gsi.go.jp/WNEW/PRESS-RELEASE/keikaku61003.html)に、二等三角点「富士山」の標高成果が3775.51mから3775.56mへ5cm上がること、'
    '「富士山の最高地点」の標高は3776mのままで変更がないことが書かれています。動画では三角点の値の変化を図で示し、3776mの改定とは言っていません。\n'
    '・低い山：徳島市公式「弁天山」(http://www.city.tokushima.tokushima.jp/kankou/keikan/benten_yama.html、最終更新2021年4月1日)は「標高が6.1mで国土地理院発行の地形図に記されている自然の山としては日本一低い山とされています」。'
    '大潟村公式(https://www.vill.ogata.akita.jp/geopark/geopark/t5.html)は、大潟富士を1995年完成の「築山」で山頂標高が海抜0mとしています。自然の山と人工の築山を区別する根拠にしました。\n'
    '・使わなかったこと：水準原点から麓の三角点へ水準測量し、そこから高低角で山頂を求める測定の詳細、二等三角点「富士白山」の存在、大潟富士のふもとから山頂まで3.776m（富士山の1/1000）という数値、'
    '1003山の一覧の他の山とその標高。\n'
    '・言い過ぎを避けた点：「日本一低い」は徳島市の「自然の山としては」「とされています」を保ち、人工の築山を含めた全面の日本一とは言い切っていません。'
    '国土地理院の1003山一覧は「主な山岳」の一覧なので、日本一低い山の公式順位表とは書いていません。2016年以前の三角点の古い値には触れていません。\n'
    '・未確認：国土地理院が「日本一低い自然の山」を直接限定して示したページは、今回開いた資料では確認できませんでした。'
    '2025年4月1日以降に全国の標高成果が実際に改定された後の数値も、今回は確認していません。'
    '大潟富士が国土地理院の地形図に自然の山として載るかも確認していません。これらは結論の「自然の山は弁天山、三角点と山頂標高は別」を変えません。\n'
    '・人物はAI生成のイメージで、実在の人物ではありません。背景映像はイメージです。実際の富士山・弁天山の映像ではありません。図・表は自作です。\n'
)

bg_note = (
    '・動画内の図（年表・左右比較）は自作です。背景の映像は FreeVideo(MiniMax H3)によるAI生成で、イメージです。'
    '実際の風景・人物ではありません。人物はAI生成のイメージで、実在の人物ではありません。\n'
)
credit = (
    '・背景映像：FreeVideo(MiniMax H3)によるAI生成映像。イメージです。実際の風景・人物ではありません。'
    '人物はAI生成のイメージで、実在の人物ではありません\n・図・表：自作'
)
CLAIMS = [
    dict(id='c1', statement='富士山の標高3776mは大正15年（1926年）に決まった',
         source_type='primary', source_url='https://www.gsi.go.jp/common/000222935.pdf',
         evidence_note='2026-11-28にPDFを開き「現在の標高3,776mと決まったのは、大正15年（1926）のことです」を確認'),
    dict(id='c2', statement='国土地理院の主な山岳標高一覧（1003山）に富士山＜剣ヶ峯＞3,776m（測定点）が載る',
         source_type='primary', source_url='https://www.gsi.go.jp/KOKUJYOHO/MOUNTAIN/1003zan20260331.pdf',
         evidence_note='2026-11-28にPDFを開き、令和8年3月31日付の該当行「富士山＜剣ヶ峯＞ 3,776 測定点」を確認'),
    dict(id='c3', statement='2024年12月24日発表で二等三角点「富士山」の標高成果が5cm上がったが、最高地点の標高3776mは変更なし',
         source_type='primary', source_url='https://www.gsi.go.jp/WNEW/PRESS-RELEASE/keikaku61003.html',
         evidence_note='2026-11-28に本文を開き「3775.56m（現在3775.51m）」と「標高は3776mのままで変更はありません」を確認'),
    dict(id='c4', statement='弁天山は標高6.1mで、国土地理院発行の地形図に記された自然の山としては日本一低いとされる',
         source_type='primary', source_url='http://www.city.tokushima.tokushima.jp/kankou/keikan/benten_yama.html',
         evidence_note='2026-11-28に徳島市公式ページを開き「自然の山としては日本一低い山とされています」の原文を確認'),
    dict(id='c5', statement='大潟富士は1995年完成の築山で、山頂の標高は海抜0m',
         source_type='primary', source_url='https://www.vill.ogata.akita.jp/geopark/geopark/t5.html',
         evidence_note='2026-11-28に大潟村公式ジオサイトを開き「完成した築山」「山頂の標高は海抜0m」を確認'),
]

NEEDS_RESEARCH = [
    '国土地理院が「日本一低い自然の山」を直接限定した页面は、今回開いた資料では未確認。答えに影響しない: 徳島市公式が「自然の山としては」と限定して「日本一低い山とされています」と書いており、結論は同じ。',
    '2025年4月1日以降の全国の標高成果の改定後に、三角点「富士山」の数値が実際にどう公開されたかは未確認。答えに影響しない: 発表本文に最高地点の標高3776mは変更なしと明記され、動画は発表時点の整理として3776mを維持する。',
    '国土地理院の1003山一覧は「主な山岳」の一覧であり、日本一低い自然の山を決める公式順位表かどうかは未確認。答えに影響しない: 低い山の断定は徳島市公式の記述のみから行い、一覧は富士山の標高値の裏付けにだけ使う。',
    '大潟富士が国土地理院発行の地形図に自然の山として記載されるかは未確認。答えに影響しない: 大潟村公式が自ら「築山」と書いており、人工の山として自然の山の比較から外す。',
]

CLAIM_MAP = {0: ['c1', 'c4'], 1: ['c1', 'c2'], 2: ['c3'], 3: ['c4', 'c5']}


def finalize_spec():
    """build() が書いた spec に、ゲート用の根拠テーブルと表示フラグを足す。"""
    src = R / 'data' / 'short_solo_mountain_extremes.json'
    spec = json.loads(src.read_text(encoding='utf8'))
    spec['hook_card'] = False
    spec['cta'] = False
    spec['tags'] = ['富士山', '弁天山', '国土地理院', '標高', '三角点', '大潟富士', '自然の山', '雑学', 'Shorts']
    spec['claims'] = CLAIMS
    spec['needs_research'] = NEEDS_RESEARCH
    for i, ids in CLAIM_MAP.items():
        spec['scenes'][i]['claim_ids'] = ids
    spec['scenes'][-1]['vid'] = 'assets/mountain_extremes/fv/clip5.mp4'
    text = json.dumps(spec, ensure_ascii=False, indent=1) + '\n'
    src.write_text(text, encoding='utf8')
    # build() が "short_solo_" + slug で書くのが正しい出力先。二重 solo_ のファイルは作らない。


def replace_first_prompt():
    p = R / 'assets' / SLUG / 'fv' / 'prompts.json'
    data = json.loads(p.read_text(encoding='utf8'))
    data[0]['text'] = WOMAN_PROMPT
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf8')


if __name__ == '__main__':
    build(SLUG, '日本一高い山と低い山は、どう定義する？', '日本一の山、どう決める？',
          '富士山3776m・弁天山6.1m', pron, scenes, bg, notes, bg_note, credit)
    fv_prompts(SLUG, [
        'A mountain ridge at dawn, to be replaced with the woman-on-ridge prompt.',
        'A snow-capped volcanic mountain summit above a sea of clouds at sunrise, layered ridges in the distance, the camera slowly gliding upward.',
        'Close view of exposed gray rock and low grass tufts near a mountain summit, distant ridges under a clear blue sky, thin clouds drifting across sunlight, the camera slowly panning across the rocky ground.',
        'A very low green hill rising gently from a flat coastal plain at dawn, wide open sky and distant mountains, soft mist over the fields, the camera slowly gliding forward.',
        'A small stack of smooth plain stones on a grassy mountain summit, distant ridges and open sky, soft afternoon light, the camera slowly drifting around the stones.',
    ])
    replace_first_prompt()
    finalize_spec()
