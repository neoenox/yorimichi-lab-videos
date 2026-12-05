"""FreeVideo の生成ジョブを監視し、完了した mp4 を所定のディレクトリへ自動配置する。

add-file が保存する *.jobs.json（name -> prompt_id）を読んでポーリングする。
完了検知と mp4 の回収は ytkit.freevideo.watch_jobs に集約している
（自前で /history をポーリングしないこと）。

usage:
  python scripts/watch_freevideo.py shorts/<slug>/freevideo_video_prompts.jobs.json --out assets/<slug>/video
  python scripts/watch_freevideo.py jobs.json --out out/clips --interval 30 --timeout 7200

セッションをまたいで使えるよう、標準出力に進捗を1行ずつ出す（ログに残すこと）。
"""
import argparse
import json
import sys
from pathlib import Path

from ytkit import freevideo as fa   # 共通部品（E:\yt-shorts-kit）

FV_OUTPUT = Path('E:/FreeVideo/runtime/ComfyUI/output')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('jobs', help='name -> prompt_id の jobs.json')
    ap.add_argument('--out', required=True, help='完成 mp4 の出力先ディレクトリ')
    ap.add_argument('--interval', type=int, default=60, help='ポーリング間隔（秒）')
    ap.add_argument('--timeout', type=int, default=14400, help='全体タイムアウト（秒）')
    a = ap.parse_args()

    jobs = json.loads(Path(a.jobs).read_text(encoding='utf8'))
    result = fa.watch_jobs(jobs, a.out, output_root=FV_OUTPUT,
                           interval=a.interval, timeout=a.timeout, log=print)
    failed = result['failed']
    print(f"done: {len(result['ok'])} ok, {len(failed)} failed {sorted(failed) if failed else ''}", flush=True)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
