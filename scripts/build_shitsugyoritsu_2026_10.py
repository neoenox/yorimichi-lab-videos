"""描画：shitsugyoritsu_2026_10 を ytcore（E:\\yt-shorts-kit）の make_short2 で書き出す。

リポジトリ内の scripts/make_short2.py は `vid`（AI生成動画の背景）を読まないため使わない。
共通パッケージ側 ytcore.make_short2 が `scenes[].vid` を優先して背景にする。
前提: VOICEVOX(127.0.0.1:50021) と tools/ffmpeg/bin の PATH、assets/<slug>/fv/clip1..7.mp4。

usage: python scripts/build_shitsugyoritsu_2026_10.py
"""
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
SLUG = 'shitsugyoritsu_2026_10'


def main():
    clips = [R / 'assets' / SLUG / 'fv' / f'clip{i}.mp4' for i in range(1, 8)]
    missing = [c.name for c in clips if not c.exists()]
    if missing:
        raise SystemExit('背景クリップが足りません: ' + ', '.join(missing))
    ff = R / 'tools' / 'ffmpeg' / 'bin'
    if ff.exists() and str(ff) not in __import__('os').environ.get('PATH', ''):
        __import__('os').environ['PATH'] = str(ff) + ';' + __import__('os').environ.get('PATH', '')

    import ytcore.make_short2 as ms2
    sys.argv = ['make_short2', f'solo_{SLUG}']
    ms2.main()


if __name__ == '__main__':
    main()
