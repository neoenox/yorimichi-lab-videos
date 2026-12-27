"""death_causes_2024（日本人の死因順位）のフリップ画像6枚と spec JSON を生成する。

usage: python scripts/make_flip_death_causes.py
出力:
    assets/death_causes_2024/flip_s1.png 〜 flip_s6.png
    data/short_death_causes_2024.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from flip_template import (
    make_bars_flip,
    make_hook_flip,
    make_note_flip,
    make_ranking_flip,
)

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets' / 'death_causes_2024'
SRC_LINE = '出典: 厚生労働省「令和6年（2024）人口動態統計（確定数）」'


def build_flips():
    make_hook_flip(
        ASSETS / 'flip_s1.png',
        label='令和6年（2024）日本の死因順位',
        big_number='23.9%',
        unit_or_sub='1位：悪性新生物（38万4,111人）',
        caption_line='日本人のおよそ4人に1人（確定数）',
        source_line=SRC_LINE,
        badge='死因1位・死亡総数の割合',
    )
    make_ranking_flip(
        ASSETS / 'flip_s2.png',
        label='日本の死因順位（確定数）',
        subtitle='令和6年（2024）死亡総数に対する割合',
        rows=[
            ('1位', '悪性新生物〈腫瘍〉', '38万4,111人', '23.9%（死亡率 319.3）', 'red'),
            ('2位', '心疾患（高血圧性を除く）', '14.1%', '死亡率 188.2 / 10万対', None),
            ('3位', '老衰', '12.9%', '死亡率 172.0 / 10万対', None),
        ],
        footer_note='※ 死亡率は人口10万対の数値',
        source_line=SRC_LINE,
    )
    make_bars_flip(
        ASSETS / 'flip_s3.png',
        label='1位 悪性新生物の規模',
        subtitle='死亡総数に占める割合（2024年確定数）',
        bars=[
            ('1位 悪性新生物〈腫瘍〉', 23.9, '23.9%（38万4,111人）', True),
            ('2位 心疾患（高血圧性を除く）', 14.1, '14.1%', False),
            ('3位 老衰', 12.9, '12.9%', False),
        ],
        footer_note='1位の死亡率は 319.3（人口10万対）',
        source_line=SRC_LINE,
    )
    make_ranking_flip(
        ASSETS / 'flip_s4.png',
        label='2位 心疾患（高血圧性を除く）',
        subtitle='1位との差は約10ポイント',
        rows=[
            ('1位', '悪性新生物〈腫瘍〉', '23.9%', '38万4,111人', None),
            ('2位', '心疾患（高血圧性を除く）', '14.1%', '死亡率 188.2 / 10万対', 'gold'),
            ('3位', '老衰', '12.9%', '死亡率 172.0 / 10万対', None),
        ],
        footer_note='※ 心疾患は高血圧性を除く区分',
        source_line=SRC_LINE,
    )
    make_bars_flip(
        ASSETS / 'flip_s5.png',
        label='3位 老衰までの上位3死因',
        subtitle='2位と3位の差は1.2ポイント',
        bars=[
            ('1位 悪性新生物〈腫瘍〉', 23.9, '23.9%', False),
            ('2位 心疾患（高血圧性を除く）', 14.1, '14.1%', False),
            ('3位 老衰', 12.9, '12.9%（死亡率 172.0）', True),
        ],
        footer_note='1位〜3位までの死亡率: 319.3 / 188.2 / 172.0',
        source_line=SRC_LINE,
    )
    make_note_flip(
        ASSETS / 'flip_s6.png',
        label='令和6年 死因順位のまとめ',
        headline='上位3死因で全体の 50.9%',
        bullets=[
            '1位：悪性新生物〈腫瘍〉 23.9%（38万4,111人）',
            '2位：心疾患（高血圧性を除く） 14.1%',
            '3位：老衰 12.9%（合計で死亡全体の半数超）',
        ],
        source_line=SRC_LINE,
        highlight_box=True,
    )


def build_spec():
    result = json.loads((ROOT / 'shorts' / 'death_causes_2024' / 'result.json').read_text(encoding='utf-8'))
    notes = (
        '・厚生労働省「令和6年（2024）人口動態統計（確定数）の概況」による死因順位。\n'
        '・1位：悪性新生物〈腫瘍〉 38万4,111人（死亡総数の23.9%、死亡率319.3/人口10万対）。\n'
        '・2位：心疾患（高血圧性を除く） 死亡総数の14.1%（死亡率188.2/人口10万対）。\n'
        '・3位：老衰 死亡総数の12.9%（死亡率172.0/人口10万対）。'
    )
    refs = [
        f"{c['statement']} — {c['source_url']}"
        for c in result['claims']
    ]
    scenes = []
    for idx, sc in enumerate(result['scenes'], start=1):
        scenes.append({
            'text': sc['narration'],
            'big': '',
            'sub': '',
            'art': f'assets/death_causes_2024/flip_s{idx}.png',
            'flip': True,
            'src_small': '出典: 厚生労働省（令和6年人口動態統計・確定数）',
            'claim_ids': sc['claim_ids'],
        })
    spec = {
        'title': result['title'],
        'hook': result['hook'],
        'notes': notes,
        'refs': refs,
        'art': 'assets/death_causes_2024/flip_s1.png',
        'scenes': scenes,
        'cta': False,
        'status': 'ready',
        'claims': result['claims'],
        'needs_research': [],
        'hook_card': False,
    }
    out = ROOT / 'data' / 'short_death_causes_2024.json'
    out.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('wrote', out.relative_to(ROOT))


if __name__ == '__main__':
    build_flips()
    build_spec()
