"""buffett_96 の result.json → レンダラ用 spec（v1.2: 動画背景）へ変換する。

使い方: python scripts/gen_buffett_spec.py
to-spec は claim_ids を写さないため、ここで result.json から戻す。
scenes[].vid にシーン別の AI 生成動画を設定し、bg-check まで実行する。
"""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable
RESULT = ROOT / "shorts/buffett_96/result.json"
SPEC = ROOT / "shorts/buffett_96/short_spec.json"
DEST = ROOT / "data/short_buffett_96.json"


def main():
    data = json.loads(RESULT.read_text(encoding="utf8"))
    r = subprocess.run([PY, str(ROOT / "scripts/shorts_standard.py"), "to-spec",
                        str(RESULT), "--slug", "buffett_96"],
                       cwd=ROOT, text=True, encoding="utf-8", errors="replace", capture_output=True)
    (ROOT / "shorts/buffett_96/to_spec.log").write_text((r.stdout or "") + (r.stderr or ""), encoding="utf8")
    if r.returncode != 0:
        raise SystemExit(1)
    spec = json.loads(SPEC.read_text(encoding="utf8"))
    spec["hook_card"] = False
    spec["cta"] = False
    for i, sc in enumerate(spec["scenes"]):
        sc["vid"] = "assets/buffett_96/video/clip%d.mp4" % (i + 1)
        sc["claim_ids"] = data["scenes"][i].get("claim_ids") or []
    spec["credit"] = "背景: AI生成動画（FreeVideo）。資料・引用はバークシャー・ハサウェイ公式発表。"
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf8")
    print("作成:", DEST)
    b = subprocess.run([PY, str(ROOT / "scripts/shorts_standard.py"), "bg-check", str(DEST)],
                       cwd=ROOT, text=True, encoding="utf-8", errors="replace", capture_output=True)
    (ROOT / "shorts/buffett_96/bg_check.log").write_text((b.stdout or "") + (b.stderr or ""), encoding="utf8")
    print("bg-check exit", b.returncode)
    return b.returncode


if __name__ == "__main__":
    sys.exit(main())
