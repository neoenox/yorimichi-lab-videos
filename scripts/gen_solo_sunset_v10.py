"""builder10: 夕焼けShort v10 用 spec。v9 から BGM 曲名だけを piano12 に戻す。

  - オーナー指示「ピアノ12でいい」: spec の bgm を 'piano12' に設定する。
    ytcore/make_short.py の mix() は spec の曲名を見ず、channel.toml の
    [bgm] file（既定 maou_bgm_piano12.mp3）をそのまま読む。このため v9 の
    apply_bgm()（BGM['file'] / BGM['credit'] のプロセス内差し替え）は不要で、
    build_solo_sunset_v10.py には存在しない。概要欄のクレジットも既定の
    ピアノ12用（BGM['credit']）になる。
  - v9 の他仕様はすべて維持: AI生成プレゼン画像2枚の overlay、3列吹き出しなし、
    話速0.95、171文字台本、「晴天時には」条件、hook_card=false、
    締め定型挨拶なし、登録誘導なし、v6の背景差し替え。

既存 mp4・spec・スクリプトは上書きしない。v10 は data/short_solo_sunset_v10.json にだけ書き出す。
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import procedure_gate
procedure_gate.require()

SRC = R / 'data' / 'short_solo_sunset_v9.json'
DST = R / 'data' / 'short_solo_sunset_v10.json'
BGM = 'piano12'
DEFAULT_FILE = R / 'assets' / 'bgm_maou' / 'maou_bgm_piano12.mp3'


def main():
    spec = json.loads(SRC.read_text(encoding='utf8'))
    scenes = spec['scenes']
    if len(scenes) != 7:
        raise SystemExit(f'想定と違うシーン数: {len(scenes)}')
    if spec.get('bgm') != 'piano41':
        raise SystemExit('v9 の bgm=piano41 が維持されていません')
    if spec.get('hook_card') is not False:
        raise SystemExit('hook_card=false が維持されていません')
    if scenes[4].get('vid') != 'assets/solo_sunset/fv/clip6.mp4':
        raise SystemExit('シーン4 の背景が v6 のままではありません')
    if scenes[5].get('vid') != 'assets/solo_sunset/fv/clip7.mp4':
        raise SystemExit('シーン5 の背景が v6 のままではありません')
    chars = sum(len(s.get('text', '')) for s in scenes)
    if chars != 171:
        raise SystemExit(f'ナレーション文字数が171ではありません: {chars}')
    if not DEFAULT_FILE.is_file():
        raise SystemExit(f'channel.toml 既定の BGM が見つかりません: {DEFAULT_FILE}')

    spec['bgm'] = BGM
    spec['bgm_reason'] = (
        'オーナー指示「ピアノ12でいい」により channel.toml の既定へ戻す。'
        'mix() は spec の曲名を見ず [bgm] file（maou_bgm_piano12.mp3）を読むため、'
        'v9 の process 内 BGM 差し替えは不要。'
    )
    DST.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n', encoding='utf8')
    print(f'ok {DST.relative_to(R)} chars={chars} bgm={BGM} (channel.toml default)')


if __name__ == '__main__':
    main()
