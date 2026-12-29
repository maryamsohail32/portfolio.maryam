"""Check that local href/src targets in index.html actually exist.

Usage: python scripts/check_local_links.py
Exits with status 1 and lists every missing file, so it can run in CI.
External URLs, anchors, and mailto/tel links are skipped.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_PREFIXES = ("http://", "https://", "//", "#", "mailto:", "tel:", "data:")


def missing_targets(html_path=ROOT / "index.html"):
    html = html_path.read_text(encoding="utf-8")
    refs = re.findall(r'(?:href|src)="([^"]+)"', html)
    missing = []
    for ref in refs:
        if ref.startswith(SKIP_PREFIXES):
            continue
        target = ref.split("#")[0].split("?")[0]
        if target and not (html_path.parent / target.lstrip("/")).exists():
            missing.append(ref)
    return missing


if __name__ == "__main__":
    missing = missing_targets()
    for ref in missing:
        print(f"Missing local target: {ref}")
    print("All local targets exist." if not missing else f"{len(missing)} missing.")
    sys.exit(1 if missing else 0)
