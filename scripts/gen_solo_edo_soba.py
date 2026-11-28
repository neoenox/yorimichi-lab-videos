"""単独Short：江戸時代にも年越しそばはあったのか（solo_edo_soba）。台本先行。

根拠は国立国会図書館レファレンス協同データベースの事例
「江戸時代、節分に年越蕎麦を食べることがあったか？」（登録番号1000127730、
提供館：東京都江戸東京博物館 図書室）。2026年11月28日に回答本文を開いて確認。
書籍の原書は未照合。結論は「ありましたが、今の大晦日そばと同じ日・同じ起源とは言い切れない」。

演出: 結論カードなし（hook_card=False）、登録誘導なし（cta=False）。
冒頭0〜3秒で問いと結論を言葉で先出しし、25〜30秒頃に「節分が12月になる」
という新しい事実を入れる。背景clip1は江戸の街を歩く女性（AI生成のイメージ、
実在の人物ではない）。人物が出るので、共通尾の「no people」は外す。
"""
import json
from pathlib import Path

from solo_spec import build, T, fv_prompts

R = Path(__file__).resolve().parents[1]
SLUG = 'edo_soba'  # build() / fv_prompts() に渡す裸のslug。spec は short_solo_edo_soba.json に出る
URL = 'https://crd.ndl.go.jp/reference/entry/index.php?id=1000127730&page=ref_view'
W = 'NDLレファ協'
TITLE = '江戸時代にも年越しそばはあった？ 今と違った「日」'
HEAD = '江戸の年越しそば、いつ食べていた？'
ANSWER = 'ありました。ただし今の大晦日とは別の日'
TAGS = ['年越しそば', '江戸時代', '節分', '大晦日', '太陰太陽暦', '食文化', '歴史', '雑学', 'Shorts']

pron = {
    '蕎麦': 'ソバ', '年越し': 'トシコシ', '年越蕎麦': 'トシコシソバ', '晦日': 'ミソカ',
    '大晦日': 'オオミソカ', '節分': 'セツブン', '暦': 'コヨミ', '太陰太陽暦': 'タイインタイヨウレキ',
    '慣例': 'カンレイ', '区別': 'クベツ', '文献': 'ブンケン', '風土記': 'フウドキ',
    '起源': 'キゲン', '大阪': 'オオサカ', '記録': 'キロク', '限りません': 'カギリマセン',
}

scenes = [
    dict(
        text='江戸にも年越しそばはあった？ はい、ただし日が違う。今の大晦日と同じとは限りません。',
        big='江戸にも年越しそば', sub='はい、ただし日が違う', src=W,
        viz=T(2.6, [('問い', '江戸に年越しそばは？'), ('答え', 'ありました'), ('ただし', '日付が違う')]),
    ),
    dict(
        text='文献には、節分の夜にそばを食べる慣例があります。『蕎麦の事典』は、本来の年越しそばは節分そばで、大晦日そばとは区別される、とされます。江戸の暦では、節分が12月に来る年もありました。',
        big='節分そばという習慣', sub='太陰太陽暦では12月に', src=W,
        viz=T(2.8, [('文献', '節分の夜に食う慣例'), ('区別', '大晦日そばと'), ('暦', '節分が12月に')]),
    ),
    dict(
        text='文化11年、大阪の風土記に、十二月三十日は晦日そば、当月の節分には年越蕎麦、とあります。暦の違いが、日付の違いでした。',
        big='大阪の風土記の記録', sub='文化11年の記述', src=W,
        viz=T(2.8, [('資料', '大坂繁花風土記'), ('年', '文化11年'), ('記述', '晦日そばと年越蕎麦')]),
    ),
    dict(
        text='ですから、今の大晦日そばと起源が同じだとは言い切れません。江戸の記録は、節分の年越しと大晦日のそばを、別に考えていました。',
        big='今と同じとは言い切れず', sub='起源は未確認', src=W,
        viz=T(2.6, [('江戸', '節分の年越し'), ('現在', '大晦日の年越し'), ('注意', '同じ起源とは限らない')]),
    ),
]

bg = [
    '江戸の木造の町並みを、無地の藍色の着物の女性が静かに歩く。実在の人物ではなくAI生成のイメージ。建物に文字や看板はない',
    '夜の静かな路地に提灯の暖かい光。人物なし・文字なし',
    '深い青い夜空の三日月と遠い山並み。雲がゆっくり流れる。人物なし・文字なし',
    '無地の木の机の上の、湯気の立つそばの器。暖かい灯り。人物なし・文字なし',
]

notes = (
    '■ 2026年11月28日に、国立国会図書館レファレンス協同データベースの事例'
    '「江戸時代、節分に年越蕎麦を食べることがあったか？」'
    '（https://crd.ndl.go.jp/reference/entry/index.php?id=1000127730&page=ref_view）'
    'の回答本文を開いて確認した整理です。回答の提供館は東京都江戸東京博物館 図書室、'
    '事例作成日は2012年9月1日、更新日は2020年1月31日です。\n'
    '・使った事実：回答は、『日本の食文化大系14そば通』（1985年）p123に年越蕎麦を'
    '「節分の夜に食う慣例がある」とあり、新装版『蕎麦辞典』（1996年）に'
    '「大晦日そばの年越しそばと区別すべき」、『蕎麦の事典』（1999年）に'
    '「本来はこの節分そばを『年越しそば』といい、『大晦日そば』と区別される」とあることを紹介しています。'
    'また、江戸時代の暦は太陰太陽暦で節分が12月中になることがあり、'
    '『蕎麦 江戸の食文化』（2001年）p203に「節分が本当の年越しとの考え方もあったので」とあることを踏まえ、'
    '『大坂繁花風土記』（文化11年）から'
    '「十二月三十日 晦日そばとて、皆々そば切く(喰)ろふ。当月節分、年越蕎麦とて食す」を引用しています。\n'
    '・動画で使わなかったこと：文化11年を西暦に換算した数字は言いませんでした。'
    '回答が挙げた書籍のうち、確認できなかった記述を新たに足していません。\n'
    '・言い過ぎを避けた点：現在の大晦日そばと同じ起源だと断定せず、「同じとは限りません」としました。'
    '節分そばと大晦日そばを区別する出典の文型を保ちました。\n'
    '・未確認：挙げられた書籍の原書（p123・p203など）は読めておらず、レファ協の回答の引用のみを確認しました。'
    '『大坂繁花風土記』の原典も未確認です。浮世絵に年越しそばが描かれているかは、'
    'NDLの資料ページを開いて確認できなかったため使いませんでした。\n'
)

BG_NOTE = (
    '・背景の映像は FreeVideo(MiniMax H3)によるAI生成で、イメージです。'
    '人物はAI生成のイメージで実在の人物ではなく、江戸の街並みや出来事の再現ではありません。\n'
)
CREDIT = (
    '・出典：国立国会図書館レファレンス協同データベース「江戸時代、節分に年越蕎麦を食べることがあったか？」'
    '（東京都江戸東京博物館図書室の回答、2026年11月28日確認）\n'
    '・背景映像：FreeVideo(MiniMax H3)によるAI生成映像。イメージです。'
    '人物はAI生成のイメージで実在の人物ではありません。実際の江戸の街並み・史実の再現ではありません\n'
    '・図・表：自作'
)

claims = [
    dict(id='c0', statement='江戸時代にも節分の夜に年越蕎麦を食べる慣例があった', source_type='primary',
         source_url=URL, evidence_note='2026-11-28にレファ協の回答本文を開いて確認。「節分の夜に食う慣例がある」との引用あり'),
    dict(id='c1', statement='節分そばは大晦日そばと区別され、本来の年越しそばとされる', source_type='primary',
         source_url=URL, evidence_note='2026-11-28にレファ協の回答本文を開いて確認。蕎麦辞典・蕎麦の事典の引用を確認'),
    dict(id='c2', statement='江戸時代は太陰太陽暦で、節分が12月中になることがあった', source_type='primary',
         source_url=URL, evidence_note='2026-11-28にレファ協の回答本文を開いて確認。暦が太陰太陽暦だった旨の記述あり'),
    dict(id='c3', statement='文化11年の大坂繁花風土記に、晦日そばと当月節分の年越蕎麦が載っている', source_type='primary',
         source_url=URL, evidence_note='2026-11-28にレファ協の回答本文を開いて確認。「十二月三十日 晦日そばとて…」の引用あり'),
]

needs_research = [
    '『日本の食文化大系14そば通』p123、新装版『蕎麦辞典』、『蕎麦の事典』、『蕎麦 江戸の食文化』p203の原書は未照合。答えに影響しない: 江戸東京博物館図書室の回答が各書の該当箇所を引用しており、動画では出典の文型どおり「とされます」で留保した。',
    '『大坂繁花風土記』の原典そのものと、文化11年を西暦へ換算した記述は未確認。答えに影響しない: 動画では文化11年とだけ言い、西暦の数字は使わなかった。',
    '浮世絵に年越しそばが描かれているかは、NDLの資料ページを開いて確認できていない。答えに影響しない: 結論は文献の回答だけで成り立ち、映像にも浮世絵を使わない。',
]

PERSON_PROMPT = (
    'A woman in a simple plain indigo kimono walking slowly along an Edo-period wooden town street '
    'at dawn, calm expression, rows of wooden merchant houses with plain shuttered fronts, '
    'damp stone pavement, soft pale morning light, the camera following quietly behind her, '
    'cinematic realistic look, no text on screen'
)

prompts = [
    PERSON_PROMPT,
    'A small paper lantern glowing in a quiet dark lane, warm light falling on wet stone ground, '
    'the camera slowly pushing forward.',
    'A narrow Edo-period lane at night seen from a low corner angle, one plain paper lantern glowing '
    'beside a dark wooden fence, wet stone ground reflecting warm light, the camera drifting slowly sideways.',
    'A simple dark ceramic bowl of buckwheat noodles on a plain wooden table, thin steam rising, '
    'warm side light, the camera slowly pulling back.',
    'A pale crescent moon high in a deep blue night sky above distant dark hills, thin clouds drifting slowly, '
    'the camera tilting gently upward.',
]


def main():
    # 現行 solo_spec.build は位置引数のみ。生成後にメタ情報と根拠テーブルを足す
    # （solo_spec.py は書き換えない）。
    build(SLUG, TITLE, HEAD, ANSWER, pron, scenes, bg, notes)

    sp = R / 'data' / f'short_solo_{SLUG}.json'
    spec = json.loads(sp.read_text(encoding='utf8'))
    spec['notes'] = notes + BG_NOTE
    spec['credit'] = CREDIT
    spec['hook_card'] = False
    spec['cta'] = False
    spec['tags'] = TAGS
    spec['claims'] = claims
    spec['needs_research'] = needs_research
    for i, ids in enumerate([['c0', 'c1'], ['c0', 'c1', 'c2'], ['c2', 'c3'], ['c1', 'c2', 'c3']]):
        spec['scenes'][i]['claim_ids'] = ids
    spec['scenes'][-1]['vid'] = f'assets/{SLUG}/fv/clip5.mp4'
    sp.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n', encoding='utf8')

    fv_prompts(SLUG, prompts)
    pp = R / 'assets' / SLUG / 'fv' / 'prompts.json'
    pdata = json.loads(pp.read_text(encoding='utf8'))
    pdata[0]['text'] = PERSON_PROMPT
    pp.write_text(json.dumps(pdata, ensure_ascii=False, indent=1) + '\n', encoding='utf8')

    print('ok', SLUG, 'scenes=', len(spec['scenes']), 'claims=', len(claims),
          'narration=', sum(len(s['text']) for s in spec['scenes'] if not s.get('end')), 'chars')


if __name__ == '__main__':
    main()
