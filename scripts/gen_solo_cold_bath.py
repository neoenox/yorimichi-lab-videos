"""単独Short：風邪のときのお風呂は昔の常識？(描画slug: solo_cold_bath / 生成器slug: cold_bath)。

根拠は 2026-11-28 に原文を開いて確認した東北大学病院・龍谷大学・TBS NEWS DIG(医師解説)・まえだ小児科医院。
solo_spec.py / 既存 gen_solo_*.py は書き換えない。生成後に spec へ根拠テーブルと表示フラグを足す。
名古屋市上下水道局のページはメンテナンス中で本文未確認のため根拠に使わない。
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from solo_spec import build, T, fv_prompts

W_HOSPITAL = '東北大学病院の解説'
W_RYUKOKU = '龍谷大学／TBS'
W_CLINIC = 'まえだ小児科医院'

pron = {
    'お風呂': 'オフロ', '入浴': 'ニュウヨク', '湯冷め': 'ユザメ', '脱水': 'ダッスイ',
    '東北大学病院': 'トウホクダイガクビョウイン', '龍谷大学': 'リュウコクダイガク',
    '小児科医': 'ショウニカイ', '体温': 'タイオン', '控える': 'ヒカエル',
    '個別': 'コベツ', '指示': 'シジ', '従って': 'シタガッテ',
}

scenes = [
    dict(
        text='風邪でお風呂はダメ？ いいえ、熱や体調が良ければ入浴は可能です。昔は湯冷めが心配されましたが、考え方は変わってきました。',
        big='風邪とお風呂', sub='熱や体調で判断', src=W_HOSPITAL,
        viz=T(2.6, [('昔', '湯冷めが心配されました'), ('いま', '熱や体調で判断します'), ('この動画', '一般論として整理します')]),
    ),
    dict(
        text='東北大学病院の解説では、発熱時は脱水に注意が必要。でも湯気で呼吸が楽になり、入浴は必ずしも禁止ではないとしています。',
        big='禁止とは限らない', sub='脱水には注意が必要', src=W_HOSPITAL,
        viz=T(2.8, [('注意', '発熱時は脱水に注意'), ('よい面', '湯気で呼吸が楽になる'), ('結論', '必ずしも禁止ではない')]),
    ),
    dict(
        text='龍谷大学は、体温37.5度以上なら入浴を控えると案内します。医師の解説では、入れる時は38から40度のお湯に5分ほどが目安です。',
        big='37.5度が目安', sub='医師の解説では38〜40度', src=W_RYUKOKU,
        viz=dict(type='compare', l_label='控える目安', l_val='37.5℃以上', r_label='医師の目安', r_val='38〜40℃・5分'),
    ),
    dict(
        text='暖房がゆき届き、湯冷めの心配はほとんどないと、医師の解説にあります。あくまで一般論であり、個別の医師の指示に従ってください。2026年11月28日時点の情報です。',
        big='湯冷めの心配は減少', sub='一般論・指示に従う', src=W_CLINIC,
        viz=T(2.8, [('昔', '家に湯船が少なかった'), ('現在', '暖房がゆき届いた'), ('注意', '個別の医師の指示を優先')]),
    ),
]

bg = [
    '冬の浴室で、タオルを持った女性が湯船の前に立ち、湯気がゆっくり立ちのぼる(人物はAI生成のイメージ、文字なし)',
    '湯気の立つ浴室と、湯船の縁に置かれた折りたたんだタオル。やわらかな光がタイルに反射する(文字なし)',
    '浴室の棚に置かれた体温計とタオルに、朝の光が差す。湯気がゆっくり揺れる(文字なし)',
    '乾いたタオルが掛かった静かな浴室。窓の曇りがゆっくり消え、やわらかな光が広がる(文字なし)',
]

notes = (
    '■ 2026年11月28日に原文を開いて確認した公的・医療の解説にもとづく整理です。'
    '健康情報なので、あくまで一般論であり、個別の医師の指示に従うことが前提です。\n'
    '・東北大学病院「発熱時のケア」(https://www.hosp.tohoku.ac.jp/hoshinoko-room/file/care01.pdf)：'
    '「発熱時は入浴を機に脱水症状が進むこともあるので注意が必要ですが、湯気で呼吸が楽になり、咳や鼻水が出やすくなるので、'
    '必ずしも入浴は禁止とも限りません」。使ったのは脱水への注意、湯気で呼吸が楽になる点、禁止ではないとする表現。'
    '「生後3カ月未満で38℃以上」などの受診目安は本題ではないため使っていない。\n'
    '・龍谷大学保健管理センター(https://www.ryukoku.ac.jp/hoken/kenko/kaze.html)：'
    '「さっと汗を流す程度は、問題ありません。体温が37.5℃以上のときには、入浴を控えましょう」。'
    '使ったのは37.5℃の目安。高熱後の洗髪の注意は尺の都合で使っていない。\n'
    '・TBS NEWS DIG 2025年12月4日、早坂信哉医師の解説(https://newsdig.tbs.co.jp/articles/-/2327873?page=4)：'
    '「熱が37.5℃以上あったり、体がきつい時は入浴を避けてください」「38℃～40℃のお湯に5分間ほど」「長湯をしない」。'
    '台本では必ず「医師の解説では」と归属を明示した。ウイルスの温度・湿気への弱さと早い回復という表現は使っていない。\n'
    '・まえだ小児科医院（院長監修、https://maeda-clinic.com/0829-01/）：'
    '「最近は暖房がゆき届いていますし、家にお風呂がある場合には、昔のように入浴後に体が冷えて『湯冷め』を起こす心配はほとんどありません」。'
    '昔と現在で考え方が変わった理由として使った。室温25〜26度・湿度60〜70%は入浴判断そのものではないため使っていない。\n'
    '・使わなかった事実・言い過ぎを避けた点：「風邪なら必ず入ってよい」「風邪なら絶対に入ってはいけない」の両方の断定を避け、'
    '熱・体調・脱水の有無で判断する形にした。「昔はみんなが禁じられた」という全称も書いていない。\n'
    '・未確認：名古屋市上下水道局「風邪のときのお風呂」(https://www.water.city.nagoya.jp/uruoi_life/category/health/3036.html)は、'
    '当日サイト全体がメンテナンス中で本文を確認できず、Wayback Machine のスナップショットも404で取得できなかったため根拠に使っていない。'
    '成人向けの公的統一ガイドラインも確認していない。\n'
    '・背景の女性はAI生成のイメージで実在の人物ではない。背景映像はFreeVideo(MiniMax H3)によるAI生成で、イメージであり、実際の入浴風景ではない。\n'
)

CLAIMS = [
    dict(
        id='c1', statement='発熱時でも入浴は必ずしも禁止ではないが脱水への注意が必要',
        source_type='primary', source_url='https://www.hosp.tohoku.ac.jp/hoshinoko-room/file/care01.pdf',
        evidence_note='2026-11-28にPDFを開き、「必ずしも入浴は禁止とも限りません」「脱水症状が進むこともある」を確認。小児向けの解説。',
    ),
    dict(
        id='c2', statement='体温37.5℃以上では入浴を控える目安がある',
        source_type='primary', source_url='https://www.ryukoku.ac.jp/hoken/kenko/kaze.html',
        evidence_note='2026-11-28に大学の原文を開き、Q2「体温が37.5℃以上のときには、入浴を控えましょう」を確認。',
    ),
    dict(
        id='c3', statement='医師の解説では、37.5℃以上か体がきつい時は避け、38〜40℃の湯に5分ほどが目安',
        source_type='primary', source_url='https://newsdig.tbs.co.jp/articles/-/2327873?page=4',
        evidence_note='2026-11-28に4ページ目本文を開き、早坂信哉医師の解説として「38℃～40℃のお湯に5分間ほど」「体がきつい時は入浴を避けてください」を確認。報道記事で公式ドメイン外の警告が出る。',
    ),
    dict(
        id='c4', statement='暖房の普及で湯冷めの心配は減ったとする小児科医の説明がある',
        source_type='primary', source_url='https://maeda-clinic.com/0829-01/',
        evidence_note='2026-11-28に院長監修の原文を開き、「昔のように入浴後に体が冷えて湯冷めを起こす心配はほとんどありません」を確認。医院のドメインで公式ドメイン外の警告が出る。',
    ),
]

NEEDS = [
    '名古屋市上下水道局の本文はメンテナンス中で未確認、Webアーカイブも404だった。答えに影響しない: 東北大学病院・龍谷大学・医師監修の解説で同じ判断基準を原文確認済みのため結論は変わらない。',
    '確認できた解説は小児・学生向けが中心で、成人全般への適用は書かれていない。答えに影響しない: 台本では「一般論であり、個別の医師の指示に従う」と明示し、全員に当てはまる断定を避けている。',
    'TBS記事の「風邪のウイルスは高温や湿気に弱い」という説明は条件ごとの裏取りをしていない。答えに影響しない: 台本では使わず、原文に載っている体温・温度・時間の目安だけを医師の解説として伝えるため結論は変わらない。',
]

WOMAN_PROMPT = (
    'A woman in soft light loungewear holding a folded towel, standing in a warm bathroom '
    'beside a bathtub with soft steam rising, calm expression, '
    'gentle light through a frosted window, cinematic realistic look'
)


def main():
    build('cold_bath',
          '風邪のときお風呂はダメ？ 今の考え方を確認',
          '風邪のお風呂、昔と今',
          '熱や体調次第で入浴は可能',
          pron, scenes, bg, notes)

    spec_path = R / 'data' / 'short_solo_cold_bath.json'
    spec = json.loads(spec_path.read_text(encoding='utf8'))

    spec['hook_card'] = False
    spec['cta'] = False
    spec['tags'] = ['風邪', 'お風呂', '入浴', '発熱', '37.5度', '健康情報', '医師の解説', 'Shorts']
    spec['claims'] = CLAIMS
    spec['needs_research'] = NEEDS
    for i, ids in enumerate([['c1', 'c4'], ['c1'], ['c2', 'c3'], ['c4', 'c2']]):
        spec['scenes'][i]['claim_ids'] = ids
    spec['credit'] = (spec.get('credit', '') +
                      '\n・人物はAI生成のイメージで実在の人物ではない')
    spec['scenes'][-1]['vid'] = 'assets/cold_bath/fv/clip5.mp4'
    spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n', encoding='utf8')

    fv_prompts('cold_bath', [
        WOMAN_PROMPT,
        'Steam rising from a calm bathtub in a softly lit bathroom, a folded towel on a wooden stool, warm light on plain white tiles, the camera slowly gliding forward.',
        'A smooth transparent glass tube with a completely plain surface resting beside a glass of water on a small wooden bathroom shelf, gentle morning light and faint steam, shallow depth of field, the camera slowly pushing in.',
        'A warmly lit bathroom interior with a quiet bathtub and a dry folded towel on a low wooden stool, amber light spreading across plain tiles, faint steam near the ceiling, the camera gliding slowly from left to right.',
        'From a higher angle, a neatly folded dry towel on a plain wooden shelf beside the rim of a calm bathtub, thin steam drifting across the water, soft even light, the camera tilting slowly downward.',
    ])
    p = R / 'assets' / 'cold_bath' / 'fv' / 'prompts.json'
    prompts = json.loads(p.read_text(encoding='utf8'))
    if len(prompts) < 1:
        raise SystemExit(f'prompts.json が空です: {p}')
    prompts[0]['text'] = WOMAN_PROMPT  # 共通の否定形を外し、見せたいものだけを書く
    p.write_text(json.dumps(prompts, ensure_ascii=False, indent=1) + '\n', encoding='utf8')

    chars = sum(len(s['text']) for s in spec['scenes'] if not s.get('end'))
    print(f'ok cold_bath ナレーション{chars}字 claims={len(CLAIMS)}')


if __name__ == '__main__':
    main()
