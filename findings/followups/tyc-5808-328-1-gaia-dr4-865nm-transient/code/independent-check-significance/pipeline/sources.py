"""Fetch public Skydex evidence with gh. Do not run third-party code."""

from pathlib import Path
import subprocess as sp
import hashlib
import json
import base64

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
ENTRY = "tyc-5808-328-1-gaia-dr4-865nm-transient"
REF = "332fdd1f6f44cad35c26cbffe1aea8a9075f7925"
FILES = {
    ENTRY + ".md": "3579952789d755dae18a63e2de082423878fdf2a",
    "full_paper.md": "dd95b7d967ef43c395e484999b1b6342738617e8",
    "results_summary.json": "3a9edf3c19b8d31614d1f74303fffa0da52e08ee",
    "verify_tyc5808_328_1.py": "602b5f022730e0505a2cc30ee21daea1f09d4e40",
}
if __name__ == "__main__":
    DATA.mkdir(exist_ok=True)
    for name, sha in FILES.items():
        path = "findings/" + ("" if name.startswith(ENTRY) else f"code/{ENTRY}/") + name
        item = json.loads(
            sp.check_output(["gh", "api", f"repos/macrogrants/skydex/contents/{path}?ref={REF}"])
        )
        buf = base64.b64decode(item["content"])
        assert hashlib.sha1(b"blob %d\0" % len(buf) + buf).hexdigest() == sha == item["sha"]
        (DATA / name).write_bytes(buf)
        print(sha, len(buf), path)
