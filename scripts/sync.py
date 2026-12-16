#!/usr/bin/env python3
"""Copy each canonical skill to its mirrors and rebuild its .skill bundle.

The source of truth for each skill is its top-level folder (suno-songwriting/,
gemini-music/). Run this after every edit:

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
SKILLS = ["suno-songwriting", "gemini-music"]
SKIP = {"__pycache__", ".DS_Store"}
FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # stable zip bytes across runs


def mirrors(name):
    return [
        os.path.join(ROOT, "skills", name),
        os.path.join(ROOT, "plugins", name, "skills", name),
    ]


def source_files(src):
    out = []
    for dirpath, dirnames, filenames in os.walk(src):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP)
        for name in sorted(filenames):
            if name in SKIP or name.endswith(".pyc"):
                continue
            full = os.path.join(dirpath, name)
            out.append(os.path.relpath(full, src))
    return out


def mirror_in_sync(src, dest, files):
    if not os.path.isdir(dest):
        return False
    for dirpath, _, filenames in os.walk(dest):
        for name in filenames:
            rel = os.path.relpath(os.path.join(dirpath, name), dest)
            if rel not in files and name not in SKIP:
                return False
    return all(
        os.path.isfile(os.path.join(dest, rel))
        and filecmp.cmp(os.path.join(src, rel), os.path.join(dest, rel), shallow=False)
        for rel in files
    )


def build_zip_bytes(name, src, files):
    import io
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in files:
            arc = name + "/" + rel.replace(os.sep, "/")
            info = zipfile.ZipInfo(arc, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            with open(os.path.join(src, rel), "rb") as f:
                z.writestr(info, f.read())
    return buf.getvalue()


def sync_skill(name, check, stale):
    src = os.path.join(ROOT, name)
    files = source_files(src)

    for dest in mirrors(name):
        if mirror_in_sync(src, dest, set(files)):
            continue
        stale.append(os.path.relpath(dest, ROOT))
        if not check:
            shutil.rmtree(dest, ignore_errors=True)
            shutil.copytree(src, dest, ignore=shutil.ignore_patterns(*SKIP, "*.pyc"))

    bundle = os.path.join(ROOT, name + ".skill")
    data = build_zip_bytes(name, src, files)
    current = open(bundle, "rb").read() if os.path.exists(bundle) else b""
    if data != current:
        stale.append(os.path.relpath(bundle, ROOT))
        if not check:
            with open(bundle, "wb") as f:
                f.write(data)


def main():
    check = "--check" in sys.argv
    stale = []
    for name in SKILLS:
        sync_skill(name, check, stale)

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
