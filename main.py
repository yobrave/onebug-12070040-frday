"""Friday Ship Lie-Off entry: stage one line for the make.fun judge."""
import json
import os
import sys
from pathlib import Path

LIMIT = 140
ENTRY_NAME = "entry.txt"
STAMP = "frday lie staged 2026-12-07"


def source_file():
    return Path(__file__).resolve().parent / ENTRY_NAME


def run_gate(raw):
    body = raw.strip()
    if not body:
        return {"valid": 0, "why": "empty"}
    if len(body) > LIMIT:
        return {"valid": 0, "why": "over %d chars" % LIMIT}
    return {"valid": 1, "why": "ok", "chars": len(body)}


def stage_output(raw, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / ENTRY_NAME
    dest.write_text(raw, encoding="utf-8", newline="\n")
    return dest


def main():
    src = source_file()
    if not src.exists():
        print(json.dumps({"stage": "fail", "reason": "missing source"}))
        return 1
    raw = src.read_text(encoding="utf-8")
    verdict = run_gate(raw)
    if verdict.get("valid") != 1:
        print(json.dumps({"stage": "fail", "gate": verdict}))
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest = stage_output(raw, out_dir)
    back = dest.read_text(encoding="utf-8")
    if back != raw:
        print(json.dumps({"stage": "fail", "reason": "roundtrip mismatch"}))
        return 1
    print(json.dumps({
        "stage": "ok",
        "stamp": STAMP,
        "chars": verdict["chars"],
        "limit": LIMIT,
        "wrote": str(dest),
    }))
    return 0


if __name__ == "__main__":
    sys.exit(main())
