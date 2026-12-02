"""ボーナス平均Shortの spec 後処理（claim_ids と公開設定を付ける）。

使い方:
  python scripts/shorts_standard.py to-spec shorts/bonus_heikin_2026/result.json \
      --slug bonus_heikin_2026 --out data/short_bonus_heikin_2026.json \
      --art-map shorts/bonus_heikin_2026/art_map.json
  python scripts/gen_bonus_heikin_2026.py

shorts_standard.to_spec は claim_ids を spec の scenes へコピーしないため、
check_short_evidence.py のゲートを通す前にこのスクリプトで付与する。
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / 'data' / 'short_bonus_heikin_2026.json'

CLAIM_IDS = [
    ['c_avg'],
    ['c_avg', 'c_coverage'],
    ['c_avg'],
    ['c_coverage'],
    ['c_size'],
    ['c_avg', 'c_coverage'],
]

CREDIT = (
    '・背景画像：ChatGPT(OpenAI)によるAI生成画像。イメージです。実際の風景・人物の写真ではありません\n'
    '・人物はAI生成のイメージで実在の人物ではない\n'
    '・図・表：自作（厚生労働省の公表値に基づく）'
)


def main():
    spec = json.loads(SPEC.read_text(encoding='utf-8'))
    if len(spec['scenes']) != len(CLAIM_IDS):
        raise SystemExit('シーン数がずれた: %d != %d' % (len(spec['scenes']), len(CLAIM_IDS)))
    for i, ids in enumerate(CLAIM_IDS):
        spec['scenes'][i]['claim_ids'] = ids
    spec['hook_card'] = False
    spec['cta'] = False
    spec['nolong'] = False
    spec['nolink'] = True
    spec['tags'] = ['ボーナス', '夏季賞与', '厚生労働省', '毎月勤労統計', '平均値', '統計', '雑学', 'Shorts']
    spec['credit'] = CREDIT
    spec['pron'] = 'shorts/bonus_heikin_2026/pron.json'
    SPEC.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    chars = sum(len(s['text']) for s in spec['scenes'] if not s.get('end'))
    print('ok bonus_heikin_2026: scenes=%d claim_ids付与, ナレーション%d字' % (len(spec['scenes']), chars))


if __name__ == '__main__':
    main()
