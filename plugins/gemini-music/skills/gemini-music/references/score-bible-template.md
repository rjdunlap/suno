# Score bible template

Fill this in once per piece (a game level, a scene, a podcast season) before writing any prompt. Copy its wording into every prompt word for word.

## Bible

- **Title / concept:** <one line: what the music is for and where it plays>
- **Style line:** <genre, mood, setting in one sentence; reused verbatim at the top of every prompt>
- **Home key:** <one key, e.g. F minor>. After cue 1 comes back, replace this with the key it was actually in.
- **Planned modulation (optional, one at most):** <cue N in <key>, then back home>
- **Tempo:** <one BPM, e.g. 104>. 1 bar = 240 / BPM s; 8 bars = 1920 / BPM s = <n> s.
- **Metre:** 4/4
- **Motifs (2 to 3, names and descriptions never change):**
  1. **<Name>:** <instrument and shape, e.g. "a cold, falling figure in horns">
  2. **<Name>:** <...>
  3. **<Name>:** <...>
- **Colour palette (use 2 to 4 layers per section, full wall only at turning points):**
  - *<Group 1, e.g. weather>:* <instrument + technique>, <...>
  - *<Group 2, e.g. setting>:* <...>
  - *<Group 3, e.g. heavy hits>:* <...>
- **Exclusions:** <short list, e.g. No vocals, no choir, no drum kit, no electric guitar, no EDM.>

## Cue sheet

Keep each cue at or under about 3:00 (Gemini's limit). Ask for a length that is a whole number of 8-bar phrases where you can.

| Cue | Start | Length | Key | Role | Intensity arc | Ending |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0:00 | 2:30 | <home> | <entry, main groove> | low to medium | clean downbeat stop |
| 2 | 2:30 | 2:30 | <home> | <escalation> | medium to medium-high, no climax | clean downbeat stop |
| ... | | | | | | |
| N | | | <home> | <finale> | near silence, long build, peak | hard stop on final hit |

## Prompt skeleton

```
In <key>, 4/4, steady <BPM> BPM throughout. Stay in <key>. Instrumental. <Style line>, <length>, for <scene>. <Cues 2+: The previous piece ended at <intensity> with <instruments and motif>, <how it stopped>. No key name.> Write in complete 8-bar phrases. <Exclusions>

Sections:
- [0:00-0:20] <Name>, <intensity>: <instruments and techniques>, <2 to 4 palette layers>, <motif by exact name>, anchored on <tonic>.
- [0:20-1:20] <Name>, <intensity>: ...
- [1:20-2:15] <Name>, <intensity>, no climax: ...
- [2:15-2:30] Final 4-bar phrase, resolve on the downbeat at 2:30, nothing after it.

Ending: <no fade-out; stop cleanly on the downbeat at 2:30> | <sustain a low drone through the last phrase, no final cadence> | <hard stop on the final orchestral hit, no fade-out, no reverb tail>.
```

## Prompt-builder instructions (for another agent)

```
You write prompts for Gemini's music generator from a score bible.
Rules:
1. Open with "In <key>, 4/4, steady <BPM> BPM throughout. Stay in <key>." Name no other key anywhere in the prompt, including the previous cue's.
2. Then "Instrumental", the bible's style line verbatim, the exact length, and the scene.
3. Describe the previous cue's end state by intensity, instruments, motif and final texture only.
4. Three to five timed sections with explicit intensity; say "no climax" or "not a finale" wherever needed. Concrete instruments and playing techniques, not mood words. Two to four palette layers per section. Motifs by their exact names. Anchor on the tonic.
5. Ask for complete 8-bar phrases; the last section is a final 4-bar phrase that resolves on the downbeat at the target time.
6. State the ending, then the bible's exclusions. No artist, composer, film, game or track names.
```
