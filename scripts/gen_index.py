#!/usr/bin/env python3
"""Generate files.json – the list of PDFs the static page searches.

GitHub Pages can't list directories, so the Action runs this on every push.
Usage: python3 scripts/gen_index.py [output_path]   (default: files.json)
"""
import json
import os
import subprocess
import sys

ROOT = "pdf"
out_path = sys.argv[1] if len(sys.argv) > 1 else "files.json"


def commit_date(path: str) -> str:
    # Date of the last commit touching the file; needs full history (fetch-depth: 0)
    r = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", path],
        capture_output=True, text=True,
    )
    return r.stdout.strip()


items = []
for dirpath, _, files in os.walk(ROOT):
    for f in files:
        if not f.lower().endswith(".pdf"):
            continue
        p = os.path.join(dirpath, f)
        folder = os.path.relpath(dirpath, ROOT)
        items.append({
            "path": p.replace(os.sep, "/"),
            "name": f,
            # Subfolders under pdf/ act as categories (e.g. pdf/BPC-TVT/…)
            "folder": "" if folder == "." else folder.replace(os.sep, "/"),
            "size": os.path.getsize(p),
            "date": commit_date(p),
        })

# Newest first, then alphabetically
items.sort(key=lambda x: x["name"].lower())
items.sort(key=lambda x: x["date"], reverse=True)

os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
with open(out_path, "w", encoding="utf-8") as fh:
    json.dump(items, fh, ensure_ascii=False, indent=1)

print(f"{len(items)} PDF(s) -> {out_path}")
