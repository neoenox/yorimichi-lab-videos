"""FreeVideo の生成ジョブを監視し、完了した mp4 を所定のディレクトリへ自動配置する。

add-file が保存する *.jobs.json（name -> prompt_id）を読んでポーリングする。
完了検知は ComfyUI の /history/<prompt_id>（実行が終わるとキーが現れる）。
成功時は <out>/<name>.mp4 へコピーし、既存ファイルがあれば <out>/old/ へ退避する。

usage:
  python scripts/watch_freevideo.py shorts/<slug>/freevideo_video_prompts.jobs.json --out assets/<slug>/video
  python scripts/watch_freevideo.py jobs.json --out out/clips --interval 30 --timeout 7200

セッションをまたいで使えるよう、標準出力に進捗を1行ずつ出す（ログに残すこと）。
"""
import argparse
import json
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import freevideo_api as fa


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('jobs', help='name -> prompt_id の jobs.json')
    ap.add_argument('--out', required=True, help='完成 mp4 の出力先ディレクトリ')
    ap.add_argument('--interval', type=int, default=60, help='ポーリング間隔（秒）')
    ap.add_argument('--timeout', type=int, default=14400, help='全体タイムアウト（秒）')
    a = ap.parse_args()

    jobs = json.loads(Path(a.jobs).read_text(encoding='utf8'))
    outdir = Path(a.out)
    outdir.mkdir(parents=True, exist_ok=True)
    old = outdir / 'old'

    pending = dict(jobs)
    failed = {}
    t0 = time.time()
    print(f'watching {len(jobs)} jobs -> {outdir} (interval {a.interval}s)', flush=True)

    while pending and time.time() - t0 < a.timeout:
        for name in list(pending):
            pid = pending[name]
            try:
                entry = fa.history(pid).get(pid)
            except Exception as e:
                print(f'{name}: history error {e}', flush=True)
                continue
            if not entry:
                continue
            st = entry.get('status', {}).get('status_str')
            if st == 'success':
                src = fa.video_of(entry)
                if src and src.exists() and src.stat().st_size > 0:
                    dest = outdir / f'{name}.mp4'
                    if dest.exists():
                        old.mkdir(exist_ok=True)
                        shutil.move(str(dest), str(old / f'{name}_{int(time.time())}.mp4'))
                    shutil.copy(src, dest)
                    print(f'{name}: saved <- {src.name} ({src.stat().st_size} bytes)', flush=True)
                    del pending[name]
                else:
                    print(f'{name}: success but output missing: {src}', flush=True)
                    failed[name] = 'output_missing'
                    del pending[name]
            elif st == 'error':
                msgs = entry.get('status', {}).get('messages', [])
                print(f'{name}: ERROR {json.dumps(msgs, ensure_ascii=False)[:300]}', flush=True)
                failed[name] = 'error'
                del pending[name]
        if pending:
            time.sleep(a.interval)

    for name in pending:
        failed[name] = 'timeout'
        print(f'{name}: TIMEOUT (still pending)', flush=True)
    print(f'done: {len(jobs) - len(failed)} ok, {len(failed)} failed {sorted(failed) if failed else ""}', flush=True)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
