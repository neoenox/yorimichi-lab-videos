"""議員定数Shortの spec 後処理（claim_ids と公開設定を付ける）。

使い方:
  python scripts/shorts_standard.py to-spec shorts/giin_teisu_31/result.json \
      --slug giin_teisu_31 --out data/short_giin_teisu_31.json \
      --pron shorts/giin_teisu_31/pron.json --art-map shorts/giin_teisu_31/art_map.json
  python scripts/gen_giin_teisu_31.py

shorts_standard.to_spec は claim_ids を spec の scenes へコピーしないため、
check_short_evidence.py のゲートを通す前にこのスクリプトで付与する。
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / 'data' / 'short_giin_teisu_31.json'

CLAIM_IDS = [
    ['c_bill'],
    ['c_salary', 'c_calc'],
    ['c_bill'],
    ['c_salary'],
    ['c_calc'],
    ['c_salary'],
    ['c_calc'],
]

CREDIT = (
    '・背景映像：FreeVideo(MiniMax H3)によるAI生成映像。イメージです。実際の議事堂・議場の映像ではありません\n'
    '・図・表：自作（衆議院の法案要綱・令和8年度予算概算要求の数値に基づく）'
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
    spec['tags'] = ['議員定数', '比例代表', '衆議院', '歳費', '予算', '政治制度', '雑学', 'Shorts']
    spec['credit'] = CREDIT
    spec['pron'] = 'shorts/giin_teisu_31/pron.json'
    SPEC.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    chars = sum(len(s['text']) for s in spec['scenes'] if not s.get('end'))
    print('ok giin_teisu_31: scenes=%d claim_ids付与, ナレーション%d字' % (len(spec['scenes']), chars))


if __name__ == '__main__':
    main()
