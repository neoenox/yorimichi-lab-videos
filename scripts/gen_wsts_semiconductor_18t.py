"""WSTS半導体Shortの spec 後処理（claim_ids と公開設定を付ける）。

使い方:
  python scripts/shorts_standard.py to-spec shorts/wsts_semiconductor_18t/result.json \
      --slug wsts_semiconductor_18t --out data/short_wsts_semiconductor_18t.json \
      --art-map shorts/wsts_semiconductor_18t/art_map.json
  python scripts/gen_wsts_semiconductor_18t.py

shorts_standard.to_spec は claim_ids を spec の scenes へコピーしないため、
check_short_evidence.py のゲートを通す前にこのスクリプトで付与する。
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / 'data' / 'short_wsts_semiconductor_18t.json'

CLAIM_IDS = [
    ['c_wsts', 'c_price'],
    ['c_wsts'],
    ['c_price'],
    ['c_price'],
    ['c_memory'],
    ['c_wsts', 'c_price', 'c_memory'],
]

CREDIT = (
    '・背景画像：FreeVideo（MiniMax H3）によるAI生成映像から抽出した1秒フレーム。イメージです。実際の半導体工場・データセンターの映像ではありません\n'
    '・数値：WSTS Autumn 2026 Forecast（2026年12月1日）に基づく自作の文字・棒グラフ\n'
    '・音声：VOICEVOX:四国めたん'
)


def main():
    spec = json.loads(SPEC.read_text(encoding='utf-8'))
    if len(spec['scenes']) != len(CLAIM_IDS):
        raise SystemExit('シーン数がずれた: %d != %d' % (len(spec['scenes']), len(CLAIM_IDS)))
    for i, ids in enumerate(CLAIM_IDS):
        spec['scenes'][i]['claim_ids'] = ids
    spec['hook_card'] = False
    spec['cta'] = False
    spec['nolink'] = True
    spec['tags'] = ['半導体', 'WSTS', 'メモリー', 'AI', '市場予測', '経済', '雑学', 'Shorts']
    spec['credit'] = CREDIT
    spec['pron'] = 'shorts/wsts_semiconductor_18t/pron.json'
    SPEC.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    chars = sum(len(s['text']) for s in spec['scenes'] if not s.get('end'))
    print('ok wsts_semiconductor_18t: scenes=%d claim_ids付与, ナレーション%d字' % (len(spec['scenes']), chars))


if __name__ == '__main__':
    main()
