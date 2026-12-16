---
name: gemini-music
description: Write Gemini (Lyria) music generation prompts for instrumental cues and multi-cue scores - game and video soundtracks, score bibles, key and tempo locking, timed sections, phrase-aligned endings, cue-to-cue handoffs, and checking what Gemini actually made.
---

# Gemini Music Prompts

Help the user get usable instrumental music out of Gemini's music generator (Lyria). The typical job is a **score**: several cues of two to three minutes that must share a key, a tempo and a set of themes, so they can be cut together or played back to back (a game level, a film scene, a podcast bed). A single standalone cue uses the same rules, minus the handoffs.

For sung songs with lyrics on Suno, use the `suno-songwriting` skill instead.

## What Gemini can and can't do

Check these before promising anything. They come from real projects, not documentation, so re-check them if the model changes.

- **About three minutes per generation.** Gemini's music tool caps a track at roughly 3:00, and full-length tracks need the Pro model (free or non-Pro use may be limited to short clips). Anything longer is built from several cues.
- **Tempo holds well.** Asked for 104 BPM, six cues all measured 103 to 104 BPM. Gemini's own claims about the BPM it used are unreliable; measure instead.
- **Key is a suggestion.** Asked for B minor, cue 1 came back in F minor, and later cues drifted around F. Plan for it: follow the key the first cue actually came back in, not the one you asked for.
- **Length runs a little long.** Asking for 2:45 returned 2:38 to 2:44; asking for 2:30 in 8-bar phrases lands close but can still overshoot. Leave room to trim on a bar line.
- **It can't hear audio it wasn't given.** Asked to review cues it only has prompts for, Gemini describes the prompts as if it had heard them, sometimes one cue off. Its listening feedback is only real when the audio file is attached to that message, and even then it can't reliably name keys.

## Workflow

1. **Lock a score bible** (one per piece or map) before writing any prompt. See [Score bible](#score-bible) and `references/score-bible-template.md`.
2. **Write cue 1**, have the user generate it, then **measure it** (`scripts/analyze_cue.py`). If the key or tempo differs from the bible, update the bible to match cue 1 and re-key every later prompt.
3. **Write the remaining cues.** Once cue 1 is known, it's fine to hand over all remaining prompts at once to save round trips. Each one carries the previous cue's end state.
4. **Lint the prompts** with `scripts/lint_prompt.py prompts.md` (one key, key first, timed sections, ending, length).
5. **Measure every cue** that comes back. Follow the key it actually came back in; don't regenerate just because the key moved, unless the cut sounds wrong.
6. **Review the joins** with the stitched audio attached (see [Getting a real review from Gemini](#getting-a-real-review-from-gemini)), then nudge cuts or regenerate only the cues that clash.

## Score bible

Lock these once, then copy them word for word into every prompt. Consistency comes from repetition; any paraphrase is a new instruction.

- **One home key** and **one tempo** for the whole piece. A deliberate modulation is allowed only at a cue boundary, one per piece at most, and Gemini may ignore it.
- **Metre**, usually 4/4.
- **Style line**: genre, mood and setting in one sentence ("Cinematic orchestral pirate adventure score with mischievous caper energy").
- **Two or three named motifs**, each with a short description that never changes ("the Ice Bell Motif, a cold, falling figure"). Name them in every cue where they appear.
- **A colour palette** of instruments and playing techniques for the setting, split into groups. Each section uses a subset; the full wall is saved for turning points.
- **Exclusions**: a short list ("No vocals, no choir, no drum kit, no electric guitar, no EDM"). Keep it short and describe what does play.
- **A cue sheet**: each cue's role, target length, start time on the timeline, intensity arc, and ending type.

## Prompt anatomy

Write each prompt in this order. Every element is there because leaving it out caused a problem.

1. **Key, metre and tempo first, then repeat the key:**
   `In F minor, 4/4, steady 104 BPM throughout. Stay in F minor.`
2. **Instrumental + style line + exact length + scene:**
   `Instrumental. Cinematic orchestral ... score, 2 minutes 30 seconds, for ...`
3. **Phrase rule:** `Write in complete 8-bar phrases.`
4. **Previous cue's end state** (cues 2+): intensity, active instruments and motifs, and how it stopped. **Never name its key**, even if it's different. Gemini latches onto any key it sees.
5. **Exclusions**, one short sentence.
6. **Three to five timed sections**, each `[m:ss-m:ss] <intensity>: <what plays>`:
   - State intensity explicitly (low, medium, medium-high, high) and say where **not** to climax ("building but no climax", "bold but not a finale").
   - Name concrete instruments and techniques (staccato low-string ostinato in eighth notes, pizzicato, sul ponticello tremolo, col legno, call-and-response) rather than mood words.
   - Anchor the harmony on the tonic: "low-string ostinato pulsing on F", "brass swells anchored on F".
   - Pick two to four palette layers per section, not all of them.
7. **Final phrase section** ending on the target time: `[2:15-2:30] Final 4-bar phrase, resolve on the downbeat at 2:30, nothing after it.` (Set its start so it really is 4 bars at your BPM; at 98 BPM that's about 2:20.)
8. **Ending line** (see below).

Never name artists, composers, films, games or existing tracks. Describe the production instead.

### Section timing and phrase length

One bar of 4/4 lasts `240 / BPM` seconds; 8 bars last `1920 / BPM`. At 98 BPM, 8 bars is about 20 s; at 129 BPM, about 15 s. Put every section boundary on a bar line, ideally a 4- or 8-bar line, so "complete 8-bar phrases" and the timestamps agree. A target length rarely divides evenly into 8-bar phrases; let the final 4-bar phrase absorb the difference. The linter flags boundaries that fall between bar lines and prints the phrase length.

### Choosing the ending

Decide per cue, from how it will be used:

- **Clean downbeat stop** (default for cues that are cut or crossfaded into the next): `Ending: no fade-out; stop cleanly on the downbeat at 2:30.`
- **Held tail / continuous handoff** (when the next cue enters over it, or for loops): ask for a sustained drone or texture for the last phrase, no final cadence.
- **Big final hit** (finale only): `Ending: hard stop on the final orchestral hit, no fade-out, no reverb tail.`

Only one cue in a score should sound like an ending.

## Handing off between cues

Carry the previous cue's end state into the next prompt so the join sounds intentional:

- Intensity level it ended at, the instruments and motif that were playing, and the final texture ("stopping on a downbeat").
- Start the next cue at a matching level: "Start straight in mid-groove, medium" after a medium ending, or "Fresh start" after a deliberate scene change.
- Use the measured end state when you have it. If you write all prompts up front, write end states from the plan and say so.
- Paste every cue into the same Gemini chat, in order, so it keeps the sound.

## Measuring cues

`scripts/analyze_cue.py cue1.mp3 cue2.mp3 ...` prints length, tempo, estimated key (with confidence) and ending type for each file. It needs `pip install librosa` (and ffmpeg for mp3). Key estimates are approximate; treat a low confidence score or a relative major/minor swap with suspicion and trust your ears.

## Getting a real review from Gemini

- Stitch the cues into one file and **attach it** to the message. Without the audio, Gemini reviews its own prompts.
- Ask about specific timestamps: for each cut, "how does the music sound just before and after m:ss? Rate the join smooth, noticeable or jarring, and say how many seconds earlier or later the cut should be."
- Ignore its key names; use measurement for keys. Its advice on timing, density and transitions is the useful part.

## Deliverable format

Give the user a markdown file with one fenced code block per cue, in order, headed `## Cue N: <role>`, plus a short note on the plan (key, BPM, cue length, phrase length in seconds) and what to send back (the mp3s). Run the linter on it before handing it over.

## References

- `references/score-bible-template.md`: blank score bible, cue sheet and prompt skeleton to fill in.
- `references/stitching.md`: joining cues on bar lines, loudness matching, slot alignment and nudging.
- `references/example-game-score.md`: a worked example from a game (six cues on a 15-minute match timeline), with the prompts that worked and what went wrong.
