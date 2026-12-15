# Album Construction

Album-building is songwriting at the macro level. The question shifts from "does this song work?" to "does this collection feel like a coherent world with movement, contrast, and purpose?"

Great albums are designed like narratives, ecosystems, or emotional arcs — not random playlists.

## The three common album modes

### 1. Narrative / story album

Each track advances a story or emotional journey. Beginning sets up the world and conflict; middle escalates; end resolves or collapses.

Use when: the concept has clear plot beats. Risk: filler tracks expose themselves quickly.

### 2. Emotional arc album

Not a literal story, but a feeling progression — the listener starts in one emotional state and ends transformed. Hope → disillusionment → acceptance. Euphoria → comedown → reflection.

Use when: the concept is a feeling, not a story. Most flexible mode.

### 3. Vibe / world-building album

Less narrative, more *environment*. Each song is a "location" or "scene." Transitions matter more than lyrical throughline. Sound palette stays consistent; moods shift.

Use when: the concept is a sonic world or aesthetic. Risk: can feel directionless if energy curve is flat.

## Flow control: the album as rollercoaster

Energy across the tracklist matters as much as energy within a song. A typical pattern:

- **Opener** — hook + identity statement
- **Early tracks** — accessible, strong singles, easy entry points
- **Mid-section** — experimental or emotional depth, the "deep cuts"
- **Climax** — biggest emotional or sonic peak (often track 7–9 of a 10–12 track album)
- **Outro** — resolution, decompression, or collapse

If three accessible tracks sit back-to-back, the listener gets fatigued by the same energy. If three deep cuts cluster, the listener loses momentum. Alternate.

## Track roles

Think of tracks like jobs, not just songs:

| Role          | Function                                              |
|---------------|-------------------------------------------------------|
| Opener        | Defines sound world instantly; strong identity moment |
| Single        | Immediate hook; accessible entry point                |
| Deep cut      | Emotional depth or experimentation                    |
| Climax track  | Highest energy or deepest emotion; often centerpiece  |
| Turning point | Shifts the album's emotional direction                |
| Outro         | Closure, fading energy, reflection                    |

A 10-track album doesn't need exactly one of each — some albums have 3 singles and 2 deep cuts and a long outro. But every track should *have a role*. If you can't name it, the track might be filler.

## Track order is storytelling

Order changes meaning. The same sad song in track 1 reads as vulnerability and tone-setting; in track 8, it reads as consequence and aftermath. Don't order by chronology of when the songs were written — order by emotional impact.

A useful exercise: for each track, write down (a) what the listener should feel going *in* and (b) what they should feel coming *out*. The "out" of one track should set up the "in" of the next.

## Transitions

Underrated. Albums feel pro when transitions are intentional:

- **Crossfades** — one track bleeds into the next
- **Shared motifs** — a melodic or lyrical phrase echoes across two tracks
- **Beat continuation** — the drum pattern carries over
- **Key relationships** — adjacent tracks are in related keys (or deliberately clash for effect)

For Suno, transitions are tricky since each track is generated independently. Workarounds:
- End one track with an outro tag that matches the next track's intro tag
- Use shared sonic palette (same metatag set) so they feel like the same world
- Mention in the intro/outro metatags what the section should fade into

## Thematic consistency without repetition

Good albums repeat *ideas*, not *songs*. Same theme (e.g., loss), but:
- Track 1 = denial
- Track 4 = anger
- Track 7 = bargaining
- Track 10 = acceptance

Different expressions of the same core theme. Vary the angle, keep the identity.

## Reusable album blueprint

A solid 10-track default to adapt:

1. Intro (world building) — `[Atmospheric][No Vocal OR Spoken Word][Sets DNA]`
2. Single (hook + identity) — strong chorus, accessible, defines the album's "sound"
3. Energy build — uptempo, momentum-driving
4. Emotional depth track — slower, more vulnerable, lyric-forward
5. Experimentation track — bend the formula (different structure, unexpected feature, key shift)
6. Peak emotional song — climax candidate; biggest payoff
7. Turning point — something changes; the album pivots
8. Darkest or quietest track — deepest dip in energy or mood
9. Resolution track — start of recovery; the listener feels the arc resolving
10. Outro (closure / fade) — `[Stripped Back][Resolution][Long Fade Out]`

## Designing an album: the process

When the user wants to build an album:

1. **Define core theme** in one sentence (not "love" but "the slow collapse of a long relationship" or "becoming a parent")
2. **Pick the mode** — narrative, emotional arc, or vibe-world
3. **Pick the emotional trajectory** — where does the listener start and end?
4. **Assign track roles** — give every track a job; cut anything that's filler
5. **Lock the sonic palette** — choose a constrained set of production DNA elements that all tracks share. (See `style-dna.md`.) Variation comes from arrangement, not from completely different worlds per track.
6. **Order for emotional impact** — draft a tracklist, then walk through the in/out feelings to check the flow
7. **Plan transitions** — even if they're loose, decide which tracks should feel connected

Then generate songs one at a time, keeping the palette consistent and varying within it.

## Keeping one singer across an album (v6)

v6 drifts in vocal character between generations, so plan the voice before the songs.

1. **Shared vocal sentence.** Write one vocal identity sentence and paste it, unchanged, into every track's Style brief ("One consistent lead: warm, close baritone, conversational in verses, open and sustained in choruses.").
2. **Lock the settings.** Same model, Variety Off, and the same Style Influence and Weirdness across the album.
3. **Voices** (formerly Personas). Upload or pick a Voice for the lead. Upload length is 15 seconds to 4 minutes. Users report mixed results on v6: some find it more consistent, others find older Voices changed timbre. Test on two songs before committing an album. *(Community, disputed)*
4. **Custom Models** (beta, Pro/Premier). Train on at least 6 of your own songs in the album's sound; up to 3 models per account; about 100 credits. Users report this is the strongest fix for v6 drifting to generic pop. Only upload tracks you own.
5. **Same mix line.** Keep the Style brief's mix sentence identical across tracks so the album sounds like one room.
6. **Recipe log.** For every keeper, record the exact Style, Exclude, model, Variety, sliders, Max Mode, and which take you kept. A simple table per album is enough:

| Track | Model | Style Influence | Weirdness | Kept take | Style text |
|---|---|---|---|---|---|
| 1. Opener | v6.1 | 85% | 25% | B | (paste) |
