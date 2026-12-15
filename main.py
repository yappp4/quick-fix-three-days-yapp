# SPDX-License-Identifier: MIT
"""Write one cheerful status line about a quick fix that became a rewrite."""

import os
import sys
from pathlib import Path

STATUS_LINE = (
    "Great news: my 5-minute quick fix shipped after 3 days and 214 commits "
    "\u2014 the fix was commit 214, and the first 213 were me renaming things "
    "until the bug confessed. \U0001f389"
)

REPO_DIR = Path(__file__).resolve().parent
if str(REPO_DIR) not in sys.path:
    sys.path.insert(0, str(REPO_DIR))


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> int:
    line = STATUS_LINE.strip()
    if not 1 <= len(line) <= 280:
        raise ValueError(f"status line must be 1-280 characters, got {len(line)}")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.parent != Path("/output"):
        try:
            os.chmod(target.parent, 0o755)
        except OSError:
            pass
    target.write_text(line + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
