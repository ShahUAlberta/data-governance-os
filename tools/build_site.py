#!/usr/bin/env python3
"""Build the DGOS web site with MkDocs.

Stages the repository's published content into build/site_src (README.md becomes index.md; folder layout is kept so
relative links still work), then runs `mkdocs build`. Output: build/site. Needs `pip install -r requirements-site.txt`.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "build" / "site_src"
INCLUDE_DIRS = ["docs", "frameworks", "templates", "examples", "catalogue"]
INCLUDE_FILES = ["ARCHITECTURE.md", "ROADMAP.md", "CHANGELOG.md", "CONTRIBUTING.md", "LICENSE"]


def main() -> int:
    if SRC.exists():
        shutil.rmtree(SRC)
    SRC.mkdir(parents=True)
    for d in INCLUDE_DIRS:
        shutil.copytree(ROOT / d, SRC / d)
    for f in INCLUDE_FILES:
        if (ROOT / f).exists():
            shutil.copy2(ROOT / f, SRC / f)
    # Files outside the staged folders (Claude skills) are not on the site: keep their link text, drop the link.
    index = (ROOT / "README.md").read_text(encoding="utf-8")
    index = re.sub(r"\[([^\]]+)\]\(\.claude/[^)]*\)", r"\1", index)
    (SRC / "index.md").write_text(index, encoding="utf-8")
    # README.md and index.md in the same folder clash in MkDocs; keep README.md as each folder's page.
    cmd = [sys.executable, "-m", "mkdocs", "build", "--clean", "-f", str(ROOT / "mkdocs.yml")]
    print("Running:", " ".join(cmd))
    return subprocess.call(cmd, cwd=ROOT)


if __name__ == "__main__":
    sys.exit(main())
