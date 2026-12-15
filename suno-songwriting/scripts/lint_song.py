#!/usr/bin/env python3
"""Lint a Suno v6 song delivered by the suno-songwriting skill.

Usage:
    python3 lint_song.py song.md
    python3 lint_song.py --style style.txt --exclude exclude.txt --lyrics lyrics.txt

A single markdown file is split on headings or labels named Style, Exclude,
and Lyrics (e.g. "## Style", "**Style**", "Style:"). When a fenced code block
follows the label, only the block's contents count.

Exit code 1 if any ERROR is found, otherwise 0. Warnings never fail.
"""

import argparse
import re
import sys

STYLE_MAX = 1000
EXCLUDE_MAX = 1000
LYRICS_MAX = 5000
STYLE_TARGET = (250, 450)
STYLE_MIN = 50
MAX_CUE_DESCRIPTORS = 3
MAX_EXCLUDE_ITEMS = 5

STRUCTURE_WORDS = {
    "intro", "verse", "pre-chorus", "prechorus", "chorus", "post-chorus",
    "bridge", "final chorus", "breakdown", "drop", "instrumental break",
    "instrumental", "outro", "instrumental outro", "fade out", "hard stop",
    "end", "silence", "guitar solo", "solo", "hook", "interlude", "break",
}

PSEUDO_PARAMS = re.compile(r"\[\s*(is_)?(max_mode|quality|max|mode)\s*:", re.I)

CLICHES = [
    "neon", "glow", "ignite", "spark", "flame", "blaze", "burning bright",
    "ember", "shattered", "broken pieces", "fragments", "crumble", "shards",
    "echoes", "whispers in the dark", "silence screams", "void", "abyss",
    "starlight", "under the stars", "midnight city", "endless sky",
    "chasing the sun", "rise above", "break free", "take flight", "soar",
    "dance in the rain", "chase my dreams", "destiny", "journey", "tapestry",
    "symphony", "ethereal", "eternity", "forevermore", "unspoken",
    "digital heart", "electric soul",
]

LABELS = ("style", "exclude", "lyrics")


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def error(self, field, msg):
        self.errors.append(f"ERROR   [{field}] {msg}")

    def warn(self, field, msg):
        self.warnings.append(f"WARNING [{field}] {msg}")


def label_of(line):
    """Return the field name if this line is a Style/Exclude/Lyrics label."""
    text = line.strip()
    text = re.sub(r"^#+\s*", "", text)            # markdown heading
    text = re.sub(r"^\d+[.)]\s*", "", text)       # numbered list
    text = text.strip("*_ ").rstrip(":").strip("*_ ").lower()
    text = re.sub(r"\s*\(.*\)$", "", text)        # "Style (producer brief)"
    for name in LABELS:
        if text == name or text == f"{name} field" or (name == "exclude" and text in ("excluded styles", "exclude styles", "styles to exclude")):
            return name
    return None


def split_document(text):
    fields = {}
    current = None
    buf = []
    for line in text.splitlines():
        name = label_of(line)
        if name:
            if current:
                fields[current] = "\n".join(buf)
            current, buf = name, []
            continue
        if current:
            # Any other heading ends the field.
            if re.match(r"^#{1,6}\s", line):
                fields[current] = "\n".join(buf)
                current, buf = None, []
                continue
            buf.append(line)
    if current:
        fields[current] = "\n".join(buf)
    return {k: unfence(v) for k, v in fields.items()}


def unfence(block):
    m = re.search(r"```[^\n]*\n(.*?)```", block, re.S)
    return (m.group(1) if m else block).strip()


def check_style(style, r):
    n = len(style)
    if n > STYLE_MAX:
        r.error("Style", f"{n} characters; Suno's limit is {STYLE_MAX}.")
    elif n < STYLE_MIN:
        r.warn("Style", f"Only {n} characters. Short Style prompts give flat output on v6.")
    elif not (STYLE_TARGET[0] <= n <= STYLE_TARGET[1]):
        r.warn("Style", f"{n} characters; target is {STYLE_TARGET[0]}-{STYLE_TARGET[1]}.")
    negs = re.findall(r"\b(?:no|without|don't|avoid)\s+[a-z][\w-]*", style, re.I)
    if negs:
        r.warn("Style", f"Inline negatives ({', '.join(sorted(set(negs)))}). Move them to Exclude.")
    if "[" in style:
        r.warn("Style", "Brackets in Style. Write it as plain sentences.")


def check_exclude(exclude, r):
    n = len(exclude)
    if n > EXCLUDE_MAX:
        r.error("Exclude", f"{n} characters; Suno's limit is {EXCLUDE_MAX}.")
    items = [i.strip() for i in re.split(r"[,\n;]", exclude) if i.strip()]
    if len(items) > MAX_EXCLUDE_ITEMS:
        r.warn("Exclude", f"{len(items)} items; 3-5 works best. Long lists can strip character.")
    for item in items:
        if re.match(r"(no|don't|do not|never)\b", item, re.I):
            r.warn("Exclude", f"'{item}': write the bare noun, not 'no X'.")
        if len(item.split()) > 4:
            r.warn("Exclude", f"'{item}': keep items to short nouns, not sentences.")


def cue_descriptors(inner):
    """Descriptors inside a bracket, excluding the structure word itself."""
    if ":" in inner:
        head, rest = inner.split(":", 1)
        parts = [p for p in re.split(r"[,|]", rest) if p.strip()]
        return parts
    parts = [p.strip() for p in re.split(r"[,|]", inner) if p.strip()]
    if len(parts) == 1 and is_structure(parts[0]):
        return []
    return parts


def is_structure(word):
    w = re.sub(r"\s*\d+[a-z]?$", "", word.strip().lower())
    return w in STRUCTURE_WORDS


def check_lyrics(lyrics, r):
    n = len(lyrics)
    if n > LYRICS_MAX:
        r.error("Lyrics", f"{n} characters; Suno's limit is {LYRICS_MAX}.")
    if PSEUDO_PARAMS.search(lyrics):
        r.error("Lyrics", "Pseudo-parameter block (e.g. [QUALITY: MAX]). v6 strips these; use the real settings.")

    lines = lyrics.splitlines()
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if not s:
            continue
        brackets = re.findall(r"\[([^\]]*)\]", s)
        outside = re.sub(r"\[[^\]]*\]", "", s).strip()
        if brackets and outside:
            # A tag sharing a line with sung text. A bare trailing [Silence] is allowed.
            if not all(b.strip().lower() == "silence" for b in brackets):
                r.warn("Lyrics", f"line {i}: tag on a lyric line can be sung ('{s[:50]}').")
        for b in brackets:
            d = cue_descriptors(b)
            if len(d) > MAX_CUE_DESCRIPTORS:
                r.warn("Lyrics", f"line {i}: cue has {len(d)} descriptors; keep to {MAX_CUE_DESCRIPTORS}.")
            if len(b) > 60:
                r.warn("Lyrics", f"line {i}: long cue ({len(b)} chars) may be sung as lyrics.")
        stacked = re.findall(r"\]\s*\[", s)
        if len(stacked) >= 2 and not outside:
            r.warn("Lyrics", f"line {i}: {len(stacked) + 1} stacked tags; use one short cue.")
        if outside and outside.endswith(","):
            r.warn("Lyrics", f"line {i}: ends with a comma, which can cause stutters. Put breath commas mid-line.")
        if re.search(r"\b\w*([aeiou])-\1(-\1)*\w*\b", outside, re.I):
            r.warn("Lyrics", f"line {i}: hyphenated vowel stretch. Repeat letters instead (shiiine).")

    tail = "\n".join(lines[-6:]).lower()
    if "[end]" not in tail:
        r.warn("Lyrics", "No [End] near the end. Add the ending stack: [Instrumental Outro] [Hard Stop] [End].")

    sung = re.sub(r"\[[^\]]*\]", "", lyrics).lower()
    found = sorted({c for c in CLICHES if re.search(rf"\b{re.escape(c)}", sung)})
    if len(found) > 1:
        r.warn("Lyrics", f"AI-cliche words: {', '.join(found)}. One at most.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("document", nargs="?", help="markdown file with Style / Exclude / Lyrics sections")
    ap.add_argument("--style")
    ap.add_argument("--exclude")
    ap.add_argument("--lyrics")
    args = ap.parse_args()

    fields = {}
    if args.document:
        with open(args.document, encoding="utf-8") as f:
            fields = split_document(f.read())
    for name in LABELS:
        path = getattr(args, name)
        if path:
            with open(path, encoding="utf-8") as f:
                fields[name] = f.read().strip()

    if not fields:
        ap.error("no Style, Exclude, or Lyrics found")

    r = Report()
    if "style" in fields:
        check_style(fields["style"], r)
    else:
        r.warn("Style", "missing")
    if "exclude" in fields:
        check_exclude(fields["exclude"], r)
    if "lyrics" in fields:
        check_lyrics(fields["lyrics"], r)

    for name in LABELS:
        if name in fields:
            print(f"{name.capitalize():8} {len(fields[name]):5} chars")
    for line in r.errors + r.warnings:
        print(line)
    if not r.errors and not r.warnings:
        print("OK")
    return 1 if r.errors else 0


if __name__ == "__main__":
    sys.exit(main())
