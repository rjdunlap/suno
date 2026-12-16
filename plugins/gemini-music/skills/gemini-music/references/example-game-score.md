# Worked example: a 15-minute game match in six cues

From the soundtrack of a pirate naval-battle game (December 2026). Each map's match lasts 15 minutes and has objectives that start at 5:00 and 10:00. The music for a map is six Gemini cues stitched into one track. This is one project's setup, not a rule: use it as a model and change the numbers to fit yours.

## Cue sheet

Slots every 2:30, so cue changes land on the objective starts. Ask for 2:30 per cue in 8-bar phrases; cues that come back long are cut on a bar line at the next slot.

| Cue | Slot | Role | Content | Ending |
| --- | --- | --- | --- | --- |
| 1 | 0:00 | Entry and main groove | Establish the setting with 2 colour layers, state the main motif early, settle into a medium groove. | clean downbeat stop |
| 2 | 2:30 | Escalation | Start mid-groove, move the main motif to low strings and tuba, add a third colour layer, medium-high, no climax. | clean downbeat stop |
| 3 | 5:00 | Objective 2: shift | Chase feel (the one planned modulation, if any), call-and-response, second motif appears. No climax. | clean downbeat stop |
| 4 | 7:30 | High tension | Home key, darker and more urgent; second motif turns menacing; strip the melody back. No climax. | clean downbeat stop |
| 5 | 10:00 | Objective 3: second wind | Big unison statement of the main motif, then a lighter variation building back up. Bold, not a finale. | clean downbeat stop |
| 6 | 12:30 | Finale | About 10 s of near silence with one colour layer, a long rising build adding every layer, full orchestra on the main motif, one huge final hit. | hard stop on the final hit |

Short rounds: the game crossfades to the finale's last stretch when a round ends early, so the finale's build has to make sense when entered part-way.

## Score bible (the frozen-sea map)

- **Style line:** Cinematic orchestral pirate adventure score with mischievous caper energy.
- **Key / tempo:** asked for B minor; cue 1 came back in **F minor at 103 BPM**, so the bible was re-keyed to F minor, 104 BPM, with cue 3 in A-flat major.
- **Motifs:** the Ice Bell Motif (a cold, falling figure), the Low-Brass Tiptoe Figure (a cheeky, sneaky line in tuba, then trombones), Darting Caper Woodwinds (quick flute or piccolo, clarinet and violin phrases with pizzicato accents).
- **Palette:** col legno strings and woodblock (ice cracking); low creaking cellos, bowed cymbal, low brass chords (frozen hulls); celesta, glockenspiel, string harmonics (ice glint); timpani and bass drum swells with horn surges (whales breaching).
- **Exclusions:** No vocals, no choir, no drum kit, no electric guitar, no EDM.

## A prompt that follows the rules (cue 2)

```
In F minor, 4/4, steady 104 BPM throughout. Stay in F minor. Instrumental. Cinematic orchestral pirate adventure score with mischievous caper energy, 2 minutes 30 seconds, continuing the previous piece: a pirate naval battle among ice cliffs and ships frozen in the ice. The previous piece ended at medium intensity with brass swells, timpani, and violins and glockenspiel on the Ice Bell Motif, stopping on a downbeat. Write in complete 8-bar phrases. No vocals, no choir, no drum kit, no electric guitar, no EDM.

Sections:
- [0:00-0:37] Start straight in mid-groove, medium: a driving staccato low-string and tuba ostinato in eighth notes pulsing on F, with Darting Caper Woodwinds. Col legno strings and woodblock clicks crack like ice.
- [0:37-1:23] Medium-high: the Ice Bell Motif (a cold, falling figure) moves down into low strings and tuba. Low creaking cellos and basses, bowed cymbal and low brass chords. Celesta and string harmonics answer high above.
- [1:23-2:21] Medium-high, building, no climax: violins and flute trade darting phrases over the ostinato, brass swells anchored on F.
- [2:21-2:30] Final 4-bar phrase: the Ice Bell Motif once more in violins, resolve on the downbeat at 2:30, nothing after it.

Ending: no fade-out; stop cleanly on the downbeat at 2:30.
```

At 104 BPM one bar is about 2.3 s and 8 bars about 18.5 s, so the section boundaries above sit on bar lines (0:37 is bar 16, 1:23 bar 36, 2:21 bar 61, 2:30 bar 65).

## The finale (cue 6)

```
In F minor, 4/4, steady 104 BPM throughout. Stay in F minor. Instrumental. Epic cinematic orchestral pirate battle finale, 2 minutes 30 seconds: the last moments of a naval battle among ice cliffs, frozen ships and breaching whales. The previous piece ended at high intensity with brass swells and the low-string and tuba ostinato, stopping on a downbeat. Write in complete 8-bar phrases. No vocals, no choir, no drum kit, no electric guitar, no EDM.

Sections:
- [0:00-0:09] Near silence: only faint celesta and high string harmonics, the Ice Bell Motif barely heard.
- [0:09-1:23] A long rising build: a low-string ostinato on F starts quietly, then col legno strings, low creaking cellos, bowed cymbal and low brass chords join, then the Low-Brass Tiptoe Figure and Darting Caper Woodwinds, growing steadily louder.
- [1:23-2:21] Peak, full orchestra: every layer together, timpani and bass drum swells with horn surges, full brass on the Ice Bell Motif.
- [2:21-2:30] One huge final orchestral hit with timpani.

Ending: hard stop on the final orchestral hit, no fade-out, no reverb tail.
```

## What happened, and what changed

- **Key drift.** Cue 1 came back in F minor instead of B minor. The six cues measured F minor, F minor, F major, D minor, C major, G minor even with F minor asked for. Early prompts also named the previous cue's key ("the previous piece ended in F minor"), and the cue 3 prompt named A-flat major next to F minor. That led to the rule: one key per prompt, said first and repeated, never the previous cue's key.
- **Tempo held.** All six measured 103 to 104 BPM.
- **Length.** Asking for 2:45 returned 2:38 to 2:44. Six cues overshot the 15:00 timeline by about 45 s, and without slot alignment the objective 3 cue started 27 s late. Fix: ask for 2:30 in 8-bar phrases with a final phrase that resolves at 2:30, and cut long cues on a bar line at the next slot.
- **Reviews.** Asked to review the cues, Gemini restated the prompts as if it had heard them, one cue off. With the stitched mp3 attached and questions about each cut's timestamp, it gave usable advice on which joins were jarring and how far to move them, but still couldn't name keys.
- **Earlier map (storm harbour).** Gemini reported 129 to 135 BPM for its cues; measurement said all were 129. Trust measurement, not Gemini's account of what it made.
