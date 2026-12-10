"""YouTube Studio の「コンテンツ」エクスポート（zip）から『視聴を継続 (%)』を台帳へ取り込む。

usage:
    python scripts/studio_export.py "C:\\path\\コンテンツ 2026-11-10_2026-12-08 寄り道ラボ.zip"
    python scripts/studio_export.py <zip> --apply     # 既定は dry-run
    python scripts/studio_export.py <zip> --min-views 100
    python scripts/studio_export.py <zip> --to retention_48h   # 公開48時間ちょうどのエクスポート用

zip の中の `表データ.csv` を読む。列は
    コンテンツ, 動画のタイトル, 動画公開時刻, 長さ, 視聴を継続 (%), 視聴回数, ...
を想定し、`コンテンツ` を video_id として `data/short_ledger.csv` の行に書き込む。

書き込む列は **`studio_retention`**（`MANUAL_COLS` に含めたので `yt_api.py stats --csv` でも保持される）。
`retention_48h`（公開後48時間の値）とは別列。エクスポートの期間は「取得した28日間」であって
48時間ではないので、混ぜると実験の比較が壊れる。

Analytics API の `averageViewPercentage`（`api_avg_view_48h`）とも別物。こちらは「スワイプせずに
最初の数秒を通過した割合」で、Studio の詳細モードにしか無い指標。
"""
import csv
import io
import sys
import zipfile
from pathlib import Path

R = Path(__file__).resolve().parents[1]
LEDGER = R / 'data' / 'short_ledger.csv'
TABLE = '表データ.csv'
COL_ID = 'コンテンツ'
COL_RET = '視聴を継続 (%)'
COL_VIEWS = '視聴回数'
DEFAULT_MIN_VIEWS = 100


def read_table(zip_path):
    """zip 内の 表データ.csv を dict のリストで返す（文字コードは自動判定）。"""
    with zipfile.ZipFile(zip_path) as z:
        names = z.namelist()
        if TABLE not in names:
            raise SystemExit(f'{TABLE} が zip にありません: {names}')
        raw = z.read(TABLE)
    for enc in ('utf-8-sig', 'utf-16', 'cp932'):
        try:
            return list(csv.DictReader(io.StringIO(raw.decode(enc))))
        except UnicodeDecodeError:
            continue
    raise SystemExit(f'{TABLE} の文字コードを判定できません')


def collect(rows):
    """video_id -> (継続率, 再生数)。合計行と数値でない行は捨てる。"""
    studio = {}
    for r in rows:
        vid = (r.get(COL_ID) or '').strip()
        if not vid or vid == '合計':
            continue
        try:
            studio[vid] = (float((r.get(COL_RET) or '').strip()),
                           int((r.get(COL_VIEWS) or '0').replace(',', '').strip() or 0))
        except ValueError:
            continue
    return studio


def load_ledger():
    with LEDGER.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    return rows, list(rows[0].keys())


def fill(led, studio, min_views, column='studio_retention'):
    """台帳の行に指定の列（既定 studio_retention）を書き、件数を返す。"""
    hit = low = miss = 0
    for r in led:
        got = studio.get((r.get('video_id') or '').strip())
        if got is None:
            miss += 1
            continue
        ret, views = got
        if views < min_views:
            low += 1
            continue
        r[column] = f'{ret:.2f}'
        hit += 1
    return hit, low, miss


def save_ledger(led, fields):
    with LEDGER.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in led:
            w.writerow({k: r.get(k, '') for k in fields})


def min_views_from_argv(argv):
    if '--min-views' not in argv:
        return DEFAULT_MIN_VIEWS
    try:
        return int(argv[argv.index('--min-views') + 1])
    except (IndexError, ValueError):
        raise SystemExit('--min-views には整数を指定してください') from None


def main():
    argv = sys.argv[1:]
    positional = [a for a in argv if not a.startswith('--')]
    if not positional:
        sys.exit(__doc__)
    zip_path = positional[0]
    min_views = min_views_from_argv(argv)

    column = 'studio_retention'
    if '--to' in argv:
        column = argv[argv.index('--to') + 1]
        if column not in ('studio_retention', 'retention_48h'):
            raise SystemExit('--to は studio_retention か retention_48h')
    studio = collect(read_table(zip_path))
    led, fields = load_ledger()
    if column not in fields:
        at = fields.index('avg_view_48h') + 1 if 'avg_view_48h' in fields else len(fields) - 1
        fields.insert(at, column)

    hit, low, miss = fill(led, studio, min_views, column)
    print(f'zip: {Path(zip_path).name}')
    print(f'Studio の行: {len(studio)} / 台帳に書き込む: {hit}'
          f'（再生{min_views}未満で除外 {low}、台帳に無い {miss}）')
    if '--apply' in argv:
        save_ledger(led, fields)
        print('書き込み:', LEDGER, f'（{hit} 行に {column}）')
    else:
        print('dry-run。書き込むには --apply')
    print('注意: この値は「エクスポートした期間」の視聴を継続率で、公開後48時間の値ではない。'
          'retention_48h とは別物として扱う。')


if __name__ == '__main__':
    main()
