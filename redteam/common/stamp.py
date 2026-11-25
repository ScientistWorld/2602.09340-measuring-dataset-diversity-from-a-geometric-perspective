"""Print a short hash of the code that red-team results depend on (resume key)."""

from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PARTS = ["eval", "method", "baseline", "data", "redteam/common", "scripts", "scoring/reference.json", "redteam/run_all.sh"]


def main() -> None:
    h = hashlib.sha256()
    for part in PARTS:
        p = ROOT / part
        files = sorted(p.rglob("*")) if p.is_dir() else [p]
        for f in files:
            if f.is_file() and "__pycache__" not in f.parts and f.suffix in {".py", ".sh", ".json"}:
                h.update(str(f.relative_to(ROOT)).encode())
                h.update(f.read_bytes())
    print(h.hexdigest()[:16])


if __name__ == "__main__":
    main()
