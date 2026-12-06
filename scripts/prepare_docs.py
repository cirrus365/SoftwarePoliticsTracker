#!/usr/bin/env python3
"""Prepare MkDocs pages from an upstream checkout (or the local README)."""

import argparse
from pathlib import Path
import shutil


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "source",
        nargs="?",
        type=Path,
        default=PROJECT_ROOT,
        help="path to the upstream checkout (defaults to this repository)",
    )
    args = parser.parse_args()

    readme = (args.source / "README.md").read_text(encoding="utf-8")
    license_text = (args.source / "LICENSE").read_text(encoding="utf-8")

    docs_dir = PROJECT_ROOT / ".build" / "docs"
    if docs_dir.exists():
        shutil.rmtree(docs_dir)
    docs_dir.mkdir(parents=True)
    (docs_dir / "index.md").write_text(readme, encoding="utf-8")
    (docs_dir / "license.md").write_text(
        "# License\n\n```text\n" + license_text.rstrip() + "\n```\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
