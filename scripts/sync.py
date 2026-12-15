#!/usr/bin/env python3
"""Copy the canonical skill to its mirrors and rebuild the .skill bundle.

The source of truth is suno-songwriting/. Run this after every edit:

    python3 scripts/sync.py          # sync mirrors and rebuild the zip
    python3 scripts/sync.py --check  # exit 1 if anything is out of date (for CI)

The zip is written with forward-slash paths so it unpacks correctly on
macOS and Linux as well as Windows.
"""

import filecmp
import os
import shutil
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "suno-songwriting")
MIRRORS = [
    os.path.join(ROOT, "skills", "suno-songwriting"),
    os.path.join(ROOT, "plugins", "suno-songwriting", "skills", "suno-songwriting"),
]
BUNDLE = os.path.join(ROOT, "suno-songwriting.skill")
SKIP = {"__pycache__", ".DS_Store"}
FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # stable zip bytes across runs


def source_files():
    out = []
    for dirpath, dirnames, filenames in os.walk(SRC):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP)
        for name in sorted(filenames):
            if name in SKIP or name.endswith(".pyc"):
                continue
            full = os.path.join(dirpath, name)
            out.append(os.path.relpath(full, SRC))
    return out


def mirror_in_sync(dest, files):
    if not os.path.isdir(dest):
        return False
    for dirpath, _, filenames in os.walk(dest):
        for name in filenames:
            rel = os.path.relpath(os.path.join(dirpath, name), dest)
            if rel not in files and name not in SKIP:
                return False
    return all(
        os.path.isfile(os.path.join(dest, rel))
        and filecmp.cmp(os.path.join(SRC, rel), os.path.join(dest, rel), shallow=False)
        for rel in files
    )


def build_zip_bytes(files):
    import io
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in files:
            arc = "suno-songwriting/" + rel.replace(os.sep, "/")
            info = zipfile.ZipInfo(arc, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            with open(os.path.join(SRC, rel), "rb") as f:
                z.writestr(info, f.read())
    return buf.getvalue()


def main():
    check = "--check" in sys.argv
    files = source_files()
    stale = []

    for dest in MIRRORS:
        if mirror_in_sync(dest, set(files)):
            continue
        stale.append(os.path.relpath(dest, ROOT))
        if not check:
            shutil.rmtree(dest, ignore_errors=True)
            shutil.copytree(SRC, dest, ignore=shutil.ignore_patterns(*SKIP, "*.pyc"))

    data = build_zip_bytes(files)
    current = open(BUNDLE, "rb").read() if os.path.exists(BUNDLE) else b""
    if data != current:
        stale.append(os.path.relpath(BUNDLE, ROOT))
        if not check:
            with open(BUNDLE, "wb") as f:
                f.write(data)

    if check:
        if stale:
            print("Out of date: " + ", ".join(stale) + ". Run python3 scripts/sync.py")
            return 1
        print("All copies in sync.")
        return 0
    print("Updated: " + ", ".join(stale) if stale else "Already in sync.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
