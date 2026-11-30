"""builder: ふたご座流星群Short v2 用 spec。v1 から字幕2点だけを直す。

  - 「出現は12月4日から20日ごろで」→「…20日頃で」（表記揺れ。本文の他の「頃」に合わせる）
  - 「明け方は40個から55個の予想です。」→「明け方は40個から55個の予想。」
    字幕は chunks(15字×2行) → wrap(60px/880px) で折るため、「予想です」の
    ままだと行末が「…予想で／す。外で15分、」と語の途中で割れる。文末を
    「予想。」にすると「明け方は40個から55個の予想。／外で15分、空を広く見て、」
    と文境界で2行に収まる（2026-11-28 実測）。

音声・尺は本文の変更に合わせて再合成する。既存の mp4・spec は上書きせず、
data/short_solo_geminids2026_v2.json と out/short_solo_geminids2026_v2.* にだけ書き出す。
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import procedure_gate
procedure_gate.require()

SRC = R / 'data' / 'short_solo_geminids2026.json'
DST = R / 'data' / 'short_solo_geminids2026_v2.json'

OLD1 = '出現は12月4日から20日ごろで'
NEW1 = '出現は12月4日から20日頃で'
OLD2 = '明け方は40個から55個の予想です。'
NEW2 = '明け方は40個から55個の予想。'


def main():
    spec = json.loads(SRC.read_text(encoding='utf8'))
    scenes = spec['scenes']
    if len(scenes) != 5:
        raise SystemExit(f'想定と違うシーン数: {len(scenes)}')
    if OLD1 not in scenes[1]['text']:
        raise SystemExit('v1 の「20日ごろ」が見つかりません')
    if OLD2 not in scenes[3]['text']:
        raise SystemExit('v1 の「明け方は40個から55個の予想です。」が見つかりません')
    scenes[1]['text'] = scenes[1]['text'].replace(OLD1, NEW1)
    scenes[3]['text'] = scenes[3]['text'].replace(OLD2, NEW2)
    DST.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n', encoding='utf8')
    print('ok', DST.name)


if __name__ == '__main__':
    main()
