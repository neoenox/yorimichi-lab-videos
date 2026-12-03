"""アーキテクチャ・エントロピー検査（凍結領域への新規追加を止める）。

正本: docs/AUTHORITATIVE_IMPLEMENTATIONS.md / docs/entropy/TASKS.md
凍結リスト: docs/entropy/frozen_scripts.txt（既存の使い捨て・旧パイプライン・スナップショット）

ルール:
  ERROR: git 追跡下の scripts/ に、凍結パターンに合うのに frozen_scripts.txt に無いファイルがある
    - scripts/_*            … 使い捨て（_queue/_regen/_schedule は gitignore 済み。追跡するなら手順を docs に）
    - scripts/*_before_*    … スナップショット複製（戻すなら git 履歴を使う）
    - scripts/nj_* gm_* hn_* … vp.py が置き換えた per-video パイプライン（hn_text.py は vp.py が使う現役ライブラリとして凍結リスト内）
  WARN : 凍結リストに無い新規の旧式 spec 生成（gen_solo_* / gen_short_specs* / build_solo_*）が
         solo_spec も shorts_standard も使っていない

使い方: python scripts/entropy_check.py
終了コード: ERROR があれば 1、WARN のみなら 0。
凍結を解除したいときは、まず docs/AUTHORITATIVE_IMPLEMENTATIONS.md を更新してから frozen_scripts.txt を編集する。
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FROZEN_LIST = ROOT / 'docs' / 'entropy' / 'frozen_scripts.txt'

PATTERNS = [
    (re.compile(r'^scripts/_[^/]*$'), '使い捨て（_接頭辞）'),
    (re.compile(r'^scripts/[^/]*_before_[^/]*\.py$'), 'スナップショット（_before_）'),
    (re.compile(r'^scripts/(nj|gm|hn)_[^/]*$'), '旧 per-video パイプライン（vp.py が正本）'),
]
LEGACY_GEN = re.compile(r'^scripts/(gen_solo_[^/]*|gen_short_specs\d*|build_solo_[^/]*)\.py$')
STANDARD_HINTS = ('solo_spec', 'shorts_standard', 'spec_common')
# 標準実装を使わない旧式の可能性がある新規ファイル（WARN。実装表: docs/AUTHORITATIVE_IMPLEMENTATIONS.md）
LEGACY_WARN = [
    (re.compile(r'^scripts/fetch_portraits_[^/]*\.py$'), ('portrait_fetch',),
     '肖像取得は scripts/portrait_fetch.py の fetch_portraits() を使う'),
    (re.compile(r'^scripts/[a-z0-9]+_maps\.py$'), ('gmaps', 'spec_kit'),
     '戦場図は scripts/gmaps.py の Maps を使う（spec 側の座標は spec_kit または各 maps の norm()）'),
    (re.compile(r'^scripts/test_[^/]*\.py$'), (),
     'pytest のテストは tests/ に置く（pytest.ini の testpaths=tests。scripts/test_* は収集されない）'),
]
# ファイル名ではなく中身で判定する WARN（spec_kit 等の標準ヘルパを自前複製していないか）
CONTENT_WARN = [
    (re.compile(r'^scripts/make_spec_[^/]*\.py$'),
     lambda t: 'def bmap(' in t and 'spec_kit' not in t,
     'battle_map spec は scripts/spec_kit.py の Maps を使う（座標換算・配置を複製しない）'),
]


def tracked_scripts():
    out = subprocess.run(['git', 'ls-files', 'scripts/'], cwd=ROOT, capture_output=True, text=True, encoding='utf8')
    if out.returncode != 0:
        raise SystemExit('git ls-files に失敗しました（git リポジトリ内で実行してください）')
    return [l.strip().replace('\\', '/') for l in out.stdout.splitlines() if l.strip()]


def frozen_set():
    if not FROZEN_LIST.exists():
        raise SystemExit(f'{FROZEN_LIST} がありません')
    return {l.strip() for l in FROZEN_LIST.read_text(encoding='utf8').splitlines() if l.strip() and not l.startswith('#')}


def main():
    files = tracked_scripts()
    frozen = frozen_set()
    errors, warns = [], []
    for f in files:
        if f in frozen:
            continue
        for pat, why in PATTERNS:
            if pat.match(f):
                errors.append(f'{f}: 凍結領域（{why}）に新規追加されています。'
                              f'標準は docs/AUTHORITATIVE_IMPLEMENTATIONS.md を参照。'
                              f'本当に必要なら docs/entropy/frozen_scripts.txt と実装表を更新してください')
                break
        else:
            text = (ROOT / f).read_text(encoding='utf8', errors='replace')
            if LEGACY_GEN.match(f) and not any(h in text for h in STANDARD_HINTS):
                warns.append(f'{f}: 旧式 spec 生成の可能性。新規は solo_spec.build()（旧 solo 形式）か '
                             f'shorts-standard/（新標準）を検討してください')
            for pat, hints, msg in LEGACY_WARN:
                if pat.match(f) and not any(h in text for h in hints):
                    warns.append(f'{f}: {msg}')
                    break
            for pat, pred, msg in CONTENT_WARN:
                if pat.match(f) and pred(text):
                    warns.append(f'{f}: {msg}')
                    break
            if f != 'scripts/entropy_check.py' and 'spec_from_file_location' in text and 'yt_api' in text:
                warns.append(f'{f}: yt_api の importlib 読み込みは副作用（トップレベル実行）を招く。'
                             f'sys.path.insert(0, scripts/) + import yt_api に直すこと')
    for w in warns:
        print('WARN', w)
    for e in errors:
        print('ERROR', e)
    print(f'entropy_check: ERROR {len(errors)} / WARN {len(warns)}（凍結 {len(frozen)} ファイル）')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
