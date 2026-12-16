#!/usr/bin/env python3
"""Measure what Gemini actually made: length, tempo, key and ending of each cue.

Usage:
    python3 analyze_cue.py cue1.mp3 cue2.mp3 ...

Prints a markdown table. Needs `pip install librosa` (and ffmpeg on PATH for mp3).
Key estimates use Krumhansl-Schmuckler profiles on harmonic chroma; a confidence
under about 0.6, or a relative major/minor pair (F minor vs A-flat major), means
check by ear. Tempo can come back doubled or halved on sparse passages.
"""

import os
import sys

MAJOR = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
MINOR = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
NOTES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
SR = 22050
SILENCE_DB = -50.0


def libs():
    try:
        import librosa
        import numpy as np
    except ImportError as e:
        sys.exit("missing Python package (%s): pip install librosa" % e.name)
    return librosa, np


def trim(np, y, frame=1024):
    n = len(y) // frame
    if n == 0:
        return y
    rms = np.sqrt((y[: n * frame].reshape(n, frame) ** 2).mean(axis=1))
    loud = np.where(20 * np.log10(rms + 1e-12) > SILENCE_DB)[0]
    if len(loud) == 0:
        return y
    return y[loud[0] * frame: (loud[-1] + 1) * frame]


def analyze(path):
    librosa, np = libs()
    y, _ = librosa.load(os.path.expanduser(path), sr=SR, mono=True)
    y = trim(np, y)
    tempo, _ = librosa.beat.beat_track(y=y, sr=SR)
    chroma = librosa.feature.chroma_cqt(y=librosa.effects.harmonic(y), sr=SR).mean(axis=1)
    best = max((float(np.corrcoef(chroma, np.roll(p, i))[0, 1]), "%s %s" % (NOTES[i], name))
               for i in range(12) for p, name in ((MAJOR, "major"), (MINOR, "minor")))
    tail, body = y[-3 * SR:], y[: max(1, len(y) - 3 * SR)]
    drop = 20 * np.log10((np.sqrt((tail ** 2).mean()) + 1e-12) / (np.sqrt((body ** 2).mean()) + 1e-12))
    ending = "hard stop" if drop > -6 else ("hit and decay" if drop > -20 else "fade-out")
    return len(y) / SR, float(np.atleast_1d(tempo)[0]), best[1], best[0], ending


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    print("| File | Length | Tempo | Key (confidence) | Ending |")
    print("| --- | --- | --- | --- | --- |")
    for path in sys.argv[1:]:
        length, tempo, key, conf, ending = analyze(path)
        print("| %s | %d:%04.1f | %.0f BPM | %s (%.2f) | %s |" % (
            os.path.basename(path), int(length // 60), length % 60, tempo, key, conf, ending))
    return 0


if __name__ == "__main__":
    sys.exit(main())
