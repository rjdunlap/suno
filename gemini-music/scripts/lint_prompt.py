#!/usr/bin/env python3
"""Lint Gemini (Lyria) music prompts written with the gemini-music skill.

Usage:
    python3 lint_prompt.py prompts.md     # every fenced code block is one prompt
    python3 lint_prompt.py prompt.txt     # a file with no code fences is one prompt

Checks each prompt for:
  - the key, metre and tempo first ("In F minor, 4/4, steady 104 BPM ..."), key repeated
  - exactly one key named anywhere in the prompt
  - "Instrumental", a phrase rule, an ending line
  - three to five timed sections [m:ss-m:ss], contiguous from 0:00
  - section boundaries on bar lines at the prompt's BPM (warning)
  - total length at or under Gemini's ~3:00 limit
  - explicit intensity words in sections, and a "no climax" or finale cue (warning)

Exit code 1 if any ERROR is found, otherwise 0. Warnings never fail.
"""

import re
import sys

MAX_SECONDS = 180
MIN_SECTIONS, MAX_SECTIONS = 3, 5
BAR_TOLERANCE_BEATS = 1.0

NOTE = r"[A-G](?:\s*-?\s*(?:flat|sharp)|b|#|♭|♯)?"
KEY_RE = re.compile(r"\b(" + NOTE + r")\s+(major|minor)\b", re.I)
BPM_RE = re.compile(r"(\d{2,3})\s*BPM", re.I)
SECTION_RE = re.compile(r"\[(\d+):(\d{2})\s*[-–]\s*(\d+):(\d{2})\]")
INTENSITY_RE = re.compile(
    r"\b(low|medium|medium-low|medium-high|high|near silence|quiet|soft|peak|"
    r"building|build|relentless|full orchestra)\b", re.I)
HEAD_RE = re.compile(
    r"^\s*In\s+(" + NOTE + r")\s+(major|minor)\s*,\s*\d+/\d+\s*,\s*(?:a\s+)?steady\s+\d{2,3}\s*BPM", re.I)


def norm_key(note, mode):
    n = re.sub(r"\s|-", "", note).lower()
    n = n.replace("flat", "b").replace("sharp", "#").replace("♭", "b").replace("♯", "#")
    return n[0].upper() + n[1:] + " " + mode.lower()


def prompts_from(text):
    blocks = re.findall(r"```[^\n]*\n(.*?)```", text, re.S)
    return blocks if blocks else [text]


def lint(prompt):
    errors, warnings = [], []
    keys = []
    for m in KEY_RE.finditer(prompt):
        k = norm_key(m.group(1), m.group(2))
        if k not in keys:
            keys.append(k)

    if not keys:
        errors.append("no key named; open with 'In <key>, 4/4, steady <BPM> BPM throughout.'")
    elif len(keys) > 1:
        errors.append("names more than one key (%s); name only this cue's key, never the "
                      "previous cue's" % ", ".join(keys))

    if not HEAD_RE.match(prompt):
        errors.append("does not open with 'In <key>, <metre>, steady <BPM> BPM'")
    if keys and len(KEY_RE.findall(prompt)) < 2:
        warnings.append("key is named only once; repeat it ('Stay in %s.')" % keys[0])

    bpms = sorted(set(int(b) for b in BPM_RE.findall(prompt)))
    if not bpms:
        errors.append("no BPM given")
    elif len(bpms) > 1:
        errors.append("more than one BPM (%s)" % ", ".join(map(str, bpms)))

    if not re.search(r"\binstrumental\b", prompt, re.I):
        warnings.append("does not say 'Instrumental'")
    if not re.search(r"\b(4|8)-bar phrase", prompt, re.I):
        warnings.append("no phrase rule ('Write in complete 8-bar phrases.')")
    if not re.search(r"^\s*Ending\s*:", prompt, re.I | re.M):
        errors.append("no 'Ending:' line (clean downbeat stop, held tail, or final hit)")

    sections = [(int(a) * 60 + int(b), int(c) * 60 + int(d)) for a, b, c, d in SECTION_RE.findall(prompt)]
    if not (MIN_SECTIONS <= len(sections) <= MAX_SECTIONS):
        errors.append("%d timed sections; use %d to %d" % (len(sections), MIN_SECTIONS, MAX_SECTIONS))
    if sections:
        if sections[0][0] != 0:
            errors.append("first section does not start at 0:00")
        for (s1, e1), (s2, e2) in zip(sections, sections[1:]):
            if s2 != e1:
                errors.append("sections not contiguous at %d:%02d / %d:%02d" % (e1 // 60, e1 % 60, s2 // 60, s2 % 60))
        for s, e in sections:
            if e <= s:
                errors.append("section %d:%02d-%d:%02d ends before it starts" % (s // 60, s % 60, e // 60, e % 60))
        total = sections[-1][1]
        if total > MAX_SECONDS:
            errors.append("total %d:%02d is over Gemini's ~3:00 limit" % (total // 60, total % 60))
        if len(bpms) == 1:
            bar = 240.0 / bpms[0]
            off = []
            for t in sorted(set([e for _, e in sections])):
                bars = t / bar
                if abs(bars - round(bars)) * 4 > BAR_TOLERANCE_BEATS:
                    off.append("%d:%02d (bar %.1f)" % (t // 60, t % 60, bars + 1))
            if off:
                warnings.append("boundaries between bar lines at %d BPM: %s. 1 bar = %.2f s, "
                                "8 bars = %.1f s" % (bpms[0], ", ".join(off), bar, 8 * bar))

    lines = [l for l in prompt.splitlines() if SECTION_RE.search(l)]
    vague = [SECTION_RE.search(l).group(0) for l in lines if not INTENSITY_RE.search(l) and not re.search(r"\bfinal\b", l, re.I)]
    if vague:
        warnings.append("no intensity stated in section(s) %s" % ", ".join(vague))
    if not re.search(r"no climax|not a finale|final hit|finale", prompt, re.I):
        warnings.append("never says where not to climax ('no climax', 'not a finale')")
    if re.search(r"\bin the style of\b|\blike (the )?(soundtrack|score) (of|from|to)\b", prompt, re.I):
        errors.append("names a reference work or artist; describe the production instead")
    return errors, warnings


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    text = open(sys.argv[1], encoding="utf-8").read()
    failed = False
    for i, prompt in enumerate(prompts_from(text), 1):
        errors, warnings = lint(prompt)
        status = "FAIL" if errors else "ok"
        print("Prompt %d: %s" % (i, status))
        for e in errors:
            print("  ERROR: " + e)
        for w in warnings:
            print("  warning: " + w)
        failed |= bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
