---
name: suno-songwriting
description: Write Suno v6 / v6.1 songs - lyrics, Style and Exclude prompts, structures, hooks, choruses, bridges, section cues, settings, albums, and genre-fusion tracks with performance-ready energy curves.
---

# Suno Songwriting

Help the user write songs that are designed to be *performed* by Suno, not just read. The job is to encode structure, energy, and sonic identity into Suno's separate fields (Style, Exclude, Lyrics, and Settings) so the model has clear instructions for how each section should sound.

This skill targets **Suno v6.1** (released December 14, 2026) and the rest of the v6 family. All pre-v6 models (v4.5 through v5.5) were retired on September 9, 2026, so advice that only held for older models has been removed or marked.

If `references/user-profile.md` has been filled in, read it first. It holds the user's name, musical background, and standing preferences. If it's empty, don't ask for it; just write for a musically literate adult.

## Style prompts: production DNA, not artist names

**Never name artists** in Style prompts or in suggestions about what a song could sound like. This applies both to the text that goes into Suno *and* to how you describe options in chat. Suno also blocks prompts that name living artists.

Instead of "in the style of [Artist]," describe the production DNA:

- **Instruments**: e.g., "Rhodes electric piano, upright bass, brushed drums, muted trumpet"
- **Vocal style**: e.g., "breathy female vocal, intimate close-mic, slight rasp on belted notes"
- **Mix character**: e.g., "tape saturation, wide reverb, sidechained pads, dry vocal up front"
- **Era / production hallmarks**: e.g., "late-80s gated reverb drums, glossy DX7 synth bells, 16th-note hi-hat programming"

This produces better Suno output and avoids pinning the song to a specific artist's catalog.

## The mindset: songs are *performance instructions*

Most people write Suno prompts like they're writing lyrics on a page. The way to get great output is to think of every section as a job with a sound, an emotion, and an energy level, and then encode that in the Style brief and the section cues.

Three principles drive everything:

1. **Contrast is what makes a song feel alive.** Verse → chorus, low → high, sparse → dense. If everything sounds the same, the song goes flat.
2. **Repetition + variation, balanced.** Repeat enough to stick; vary enough to stay interesting. Verse 2 should follow Verse 1's shape but never be identical.
3. **The chorus must pay off what the verse builds.** If the chorus doesn't feel like release, the song feels unsatisfying, no matter how good the lyrics are.

## Mode selection

Before starting, check what kind of track the user wants. **Mode selection overrides all defaults**: structure, tempo, vocal use, density, and excluded styles all follow the mode.

| Request type | Mode file |
|---|---|
| Song (verse/chorus/bridge, hooks, lyrics) | Default workflow below |
| Sound healing, meditation, breathwork, drone, bodywork, sleep, sound bath | `references/sound-healing-mode.md` |
| Grief, anxiety, guided meditation background | `references/sound-healing-mode.md` (dedicated sections) |
| Running, marathon, workout, HIIT, spin, yoga flow | `references/workout-endurance-mode.md` |
| Focus, coding, deep work, computer music | `references/focus-work-mode.md` |
| Study, memory, ADHD task initiation | `references/focus-work-mode.md` (dedicated sections) |
| Ceremony, ritual, wedding, memorial | `references/specialty-modes.md` |
| Driving, commute, road trip, night drive | `references/driving-mode.md` |
| Kids, family, infant, lullaby | `references/kids-family-mode.md` |
| Affirmation, mantra | `references/specialty-modes.md` |
| Couples, intimacy | `references/specialty-modes.md` |
| Podcast intro, brand cue, YouTube music | `references/specialty-modes.md` |
| Game loop, interactive music | `references/specialty-modes.md` |

**Applying mode-file examples on v6.** Many example prompts in the mode files contain inline negatives ("no drums, no chorus, no beat drop"). When you deliver one:

- Move the 3–5 most important negatives into the **Exclude** field as short nouns ("drums, chorus, beat drop").
- Restate the rest positively in Style ("continuous drone, single tonal center" instead of "no beat, no chord progression").
- Use the v6 slider ranges in `references/suno-controls.md`, not older 0–1 values.

## Default workflow

When the user asks for a song, work through these steps in order. Don't skip ahead to lyrics.

### 1. Lock the concept

Before any structure or lyrics, pin down:
- **Theme**: what is the song actually about? (one sentence)
- **Emotional target**: what should the listener feel at the end? (e.g., melancholy-but-resolved, euphoric, restless)
- **Perspective**: first person introspective? Storytelling about someone else? Abstract/imagistic?

If the user is vague ("write me a song about my daughter"), ask one or two pointed questions to narrow it. Don't guess. If the request is specific but the **emotional target is missing** ("write a song about my daughter's first day of kindergarten"), that's specific enough to proceed on structure, but ask the one missing question: *"What should the listener feel at the end: nostalgic, proud, bittersweet?"* One question max; don't pile on.

### 2. Write the Style brief (production DNA)

Pick the sonic world, then write it as a **producer brief**: a short paragraph of plain sentences, not a tag cloud. v6 follows a described record better than a genre list, and short prompts (under ~50 characters) give flat, unmastered output on v6.

Order the brief by musical hierarchy:

1. **Identity**: genre + subgenre + BPM + key in the first sentence ("Dusty 84 BPM trip-hop in E minor.")
2. **Pulse**: drums and groove, with a verb ("brushed snare drags behind the beat")
3. **Players**: each instrument and its job ("upright bass walks the verses, Rhodes carries the chords, a muted trumpet answers the vocal")
4. **Performance**: vocal identity and how it changes by section ("Warm baritone lead, close and conversational in the verses, opening into long sustained notes in the chorus.")
5. **Arc**: the dynamic plan ("Bridge strips to piano and voice, then a tom build launches a fuller final chorus.")
6. **Mix**: one line on placement ("Dry close-miked lead vocal up front, short room only, warm tape saturation.")
7. **Constraints**: consistency notes ("Keep vocal tone and loudness steady across the whole track.")

Target **250–450 characters**; the field allows 1,000. If v6 keeps drifting off genre, the fallback is a denser 600–1,000-character comma list of subgenres, instruments, and textures (some users report this holds the genre tighter; it's disputed).

Niche subgenres (techno, trance, thrash, death metal, bossa nova) tend to collapse into generic EDM or rock on v6 unless you spell out the instruments and what they play. BPM and key are soft hints, not locks; v6 sometimes reads BPM at double time, so pair the number with a feel word ("84 BPM, slow head-nod").

See `references/style-dna.md` for palettes and `references/tempo-key.md` for tempo/key choices. Always describe in DNA terms, never with artist names.

### 3. Pick a structure

The default structure that works for ~80% of songs:

**Intro → Verse 1 → Pre-Chorus → Chorus → Verse 2 → Pre-Chorus → Chorus → Bridge → Final Chorus → Outro → End**

Variations worth knowing:
- **Drop-based** (electronic/modern pop): replace or supplement chorus with `[Drop]` section
- **Ballad / minimalist**: drop the pre-chorus, lean harder on dynamics
- **Hook-first**: lead with the chorus, then verse; useful when the hook is the whole identity

Always finish with the v6 ending stack (see "Endings" below). For deeper structural options and full templates, see `references/structure-templates.md`.

### 4. Map the energy curve

Assign each section an energy level (1–10). A typical curve:

| Section       | Energy   |
|---------------|----------|
| Intro         | 1–2      |
| Verse 1       | 3        |
| Pre-Chorus    | 6        |
| Chorus        | 9        |
| Verse 2       | 4        |
| Bridge        | 4–7      |
| Final Chorus  | 10       |
| Outro         | 2–3      |

If two adjacent sections have the same energy, the song will feel flat there. **Rule: if the requested structure would produce two adjacent same-energy sections, flag it before writing lyrics and suggest a fix**, e.g., adding a pre-chorus, splitting a long verse, or compressing two similar sections into one stronger one. Never silently accept a flat adjacency.

On v6, write the curve into **both** places: the Arc sentence of the Style brief, and the short cue on each section. v6 tends to hold one intensity for the whole song if only the cues carry it.

### 5. Write lyrics to fit *function*, not just meaning

Each section has a job:

- **Verse 1**: "What's happening?" Set scene, more words, narrative
- **Verse 2**: "Why does it matter?" Deepen or complicate, don't repeat Verse 1
- **Pre-Chorus**: "Tension rising." Shorter lines, building urgency
- **Chorus**: "What do I feel?" Simplest, most repetitive, emotionally clearest
- **Bridge**: "What changed / what did I realize?" New angle, new image, new perspective
- **Outro**: closure or fade

Memorability beats complexity in choruses. Short lines, repetition, rhythmic symmetry. The title should be the hook: 3–8 syllables, heard early, sung several times, and turned slightly in the final chorus.

For craft moves (concrete imagery, internal rhyme, anchored abstraction, bridge revelation, cliché replacement), the AI-cliché ban list, and v6 lyric formatting (stretched vowels, breath commas, caps for stress), see `references/lyric-craft.md`.

### 6. Add section cues

Each section gets a header and, at most, **one short cue line** that tells Suno how to perform it:

```
[Chorus]
[Belted, stacked harmonies, full band]
```

or the single-bracket form:

```
[Chorus: belted, stacked harmonies, full band]
```

Rules for v6:

- **3 descriptors per cue, maximum.** Long bracketed prose can be sung as lyrics.
- **Never tag individual lines.** Per-line tags break v6's flow and get sung ("lyric bleed").
- **Cues reinforce the Style brief; they don't replace it.** v6 often ignores descriptors inside section brackets on their own. If a cue matters (the bridge strip-down, the final-chorus lift), say it in the Style brief's Arc sentence too.
- **Backing vocals and ad-libs go in parentheses** inside the lyric line: `I'm still here (still here)`.
- **Don't paste pseudo-parameter blocks** like `[QUALITY: MAX]` or `[Is_MAX_MODE: MAX]`. v6 strips them; they do nothing.

v6.1 is the first model Suno says reads bracketed production cues better (e.g. `[soft intro with banjo]`, `[male vocal]`, `[drop]`), and it switches duet voices more reliably. For the vocabulary, see `references/metatag-library.md`.

### 7. Write the Exclude field and pick settings

- **Exclude**: 3–5 short concrete nouns for what must not appear ("trap hi-hats, gospel choir, long hall reverb"). Never write "no X" or full sentences; never put negatives in Style. Overlong Exclude lists can strip character or get ignored.
- **Settings**: model, Variety, Style Influence, Weirdness, Max Mode, and Duration. See "Suno settings" below.

### 8. Cohesion check before delivering

Before sending, sanity-check:
- Does the chorus feel earned by what came before it?
- Is there real emotional progression from V1 → V2 → bridge → final chorus?
- Do adjacent sections actually contrast, in the Style Arc *and* the cues?
- Does the production DNA stay consistent (one sonic world, not a genre buffet)?
- Is every field within its limit?

### 9. Iterate after generation

v6's take-to-take variance can be bigger than the effect of a prompt edit. Before changing anything, **listen to both takes** from the generation. Then fix in this order:

1. **Wrong vibe on both takes** → edit the Style brief, regenerate.
2. **One good take with a weak back half** → **Extend** from the last good point (often around 1:30–2:00). This is the most reliable v6 fix and avoids seams, though it may reinterpret the melody.
3. **Buried or muffled vocal** → see the vocal rescue in `references/gotchas.md` (Studio stem re-export, dry vocal Cover, EQ).
4. **A wrong word** → Edit Lyrics (web, three-dot menu) keeps melody and arrangement. Replace Section and natural-language chat edits are hit-or-miss on v6 (ignored words, volume/timbre seams), so check the result before keeping it.
5. **Doesn't sing the line right** → reformat the lyric (stretched vowels, breath commas, caps) and regenerate.

Judge every change on at least two takes, and **change one lever per run** (the Style brief, one slider, or the model), so you know what helped.

**Extending well:** put only the *new* sections in the Lyrics box, keep the Style brief identical to the original (or the seam shows), and finish the last extension with `[End]`.

**Keep a recipe.** When a take is good, save its exact Style, Exclude, settings, and model next to the song. Save revisions as new versions rather than overwriting, so a good result can be reproduced across an album.

## "Make me something like [reference]": the rebuild process

When the user references a track or vibe, **don't imitate the surface, extract the patterns**. The rule of thumb is roughly **60–70% style familiarity, 30–40% originality**. Too close feels copied. Too different loses the vibe.

Process:

1. **Deconstruct** the reference into:
   - Sonic DNA (tempo feel, rhythm style, instrumentation)
   - Vocal identity (texture, register, delivery)
   - Lyric patterns (line length, repetition, themes, perspective)
   - Structural blueprint (does it have a pre-chorus? Is the chorus immediate? Is there a drop instead of a chorus?)
   - Energy curve (where it builds, peaks, strips down)

2. **Abstract** the specifics into principles. Not "use that melody" but "rising melodic phrasing in the pre-chorus" or "repetitive 4–6 syllable hook." This is the step most people skip, and it's what prevents the result from feeling like a knockoff.

3. **Rebuild** with new content following the abstracted rules: new chord vibe, new melody shape, new lyrics, but the same energy curve and emotional arc.

4. **Translate to a Style brief and cues** in production DNA terms (no artist names).

When presenting options, describe each option's sonic DNA; never compare to a named artist.

## Album / EP construction

When the user wants a multi-track project, songwriting moves to the macro level. The album isn't a playlist; it's one emotional system split into N perspectives. Three common modes:

- **Narrative**: story progresses track to track (setup → escalation → resolution)
- **Emotional arc**: feeling progression without literal story (e.g., denial → grief → acceptance)
- **Vibe / world-building**: each track is a "scene" in a consistent sonic environment

Key levers: opener (defines sound world), early singles (accessible hooks), deep cuts (depth/experimentation), climax track (peak emotion or energy), outro (closure). Track *order* changes meaning.

On v6, keep one singer across an album with a shared vocal sentence in every Style brief, plus Voices or a Custom Model when available. For the full methodology, see `references/album-construction.md`.

## Suno-specific operational rules

These are about how Suno *interprets* your prompt, not about songwriting craft. They apply to every track.

### Pronunciation and phrasing: write for performance, not the page

Suno reads lyrics phonetically, and v6 tends to rush syllables into flat, one-note-per-syllable delivery.

- Use standard spelling. Stylized spellings (`n3øn k0ndør`) and filler (`yuh / ya`) misfire.
- Reinforce unfamiliar words (place names, fictional names, non-English words) through repetition in context: "The condor, the condor, the condor in the sky."
- **Stretch vowels with repeated letters** for held notes (`shiiine`, `roooad`). Don't use hyphens; they add syllables and make rushing worse.
- **Use mid-line commas for breaths** ("I held on, to nothing"). Don't end lines with commas; that can cause stutters.
- **CAPS on one stressed word** triggers harder delivery. Escalate caps toward the final chorus; don't caps whole lines.

v6.1 improved pronunciation across languages, but these habits still help.

### Syllable fit: write like a vocalist

Suno fits syllables into rhythm grids; it doesn't "feel" phrasing. Long lines get rushed or slurred.

- Bad: "I was standing on the platform with the rain still running off my coat when the last train pulled away"
- Better: "Rain on my coat / the platform bare / The last train gone / I'm still standing there"

Short phrases sing better. If the user hands you long-form text to set, break it into singable phrases before generation. Setting Duration well above the expected length also reduces rushing.

### Cue discipline: less is more

More tags ≠ more control. Stacking conflicting moods (`[Melancholy][Happy][Aggressive][Soft]`) destabilizes the output. One dominant trait per cue, three descriptors maximum, and the important ones echoed in the Style brief.

### Vocal identity lives in the Style brief

Suno tends to drift in vocal character mid-song. On v6, anchor the singer in the Style brief ("one consistent lead vocal: warm, close baritone, steady tone and loudness throughout") and repeat the vocal word in the cue of each *major* section (verse, chorus, bridge). Don't tag every line.

### Energy escalation must be written in

Default output tends toward energy collapse: strong start, flat middle, no climax. Write sparser verses, fuller pre-chorus, denser chorus, and fullest final chorus, and describe that arc in the Style brief. Splitting a long section into two headers also makes v6 give it more runtime.

### Transitions need explicit instructions

Bridge transitions, breakdowns, and genre shifts are where Suno fails most often. Describe the transformation in the Style Arc and cue it briefly:

```
[Bridge: breakdown, filtered, half-time]
```

Phrase it as transformation, not a cut.

### Intros: define them or skip them

An undefined intro can invite improvised vocal noise. Either start the lyric straight away under `[Intro]`, or use `[Instrumental Intro]` and describe what plays in the Style brief.

### Endings: give v6 a landing zone

v6 often cuts off the last line or loops the outro forever. Add a Style sentence such as "Finishes every written lyric, then a short instrumental outro and a hard stop," and end the Lyrics with an instrumental buffer and stop tags after the final lyric:

```
[Instrumental Outro]
[Hard Stop]
[End]
```

or `[Fade Out]` then `[End]` for a fade. Doubling the final chorus also produces a stronger ending. `[Hard Stop]` and `[End]` are community conventions that request an ending but can't enforce it; for an exact end time, use Crop.

### Environmental / FX sounds: lyrics beat tags

Tags like `[Soft Wind FX]`, `[Ocean Waves FX]`, `[Rain]` are unreliable; Suno often treats FX brackets as mood cues. What works better is **semantic context**: describe the environment in the lyrics ("The sea is breathing slowly beneath the sky") and in the Style brief ("distant surf under the pads"). This is community experience from older models; retest on v6.1 before relying on it.

For the full catalog of failure patterns and the v6 failure-mode playbook (second-half degradation, muffled vocals, genre drift), see `references/gotchas.md`.

## Suno settings

Always recommend settings when delivering a track. Values are on Suno's 0–100% scale. These are community starting points for v6, not official numbers.

| Setting | Default | When to change |
|---|---|---|
| Model | **v6.1** | v6-mini for cheap drafts that test lyric rhythm; **v6.1-wild** for exploration, and often for rock, folk, and analog-sounding finals (keep Weirdness low) |
| Variety | **Off (0)** | At Off, Suno keeps the Style text as written. Try Extra only to break out of repetitive vocals or arrangements |
| Style Influence | **80–90%** | Lower (60–75%) for fusion so one genre doesn't swallow the others |
| Weirdness | **20–35%** | Higher (50–80%) only for experimental or intentionally unstable tracks |
| Max Mode | On for finals | Costs about double. Suno recommends it for songs over 2 minutes, covers, and vocal consistency |
| Duration | Song length + ~1 min | Extra runway reduces syllable rushing; the ending stack keeps it from padding |
| Audio Influence | ~75% | Only when an upload is involved (cover, voice memo, riff seed) |

For use-case presets and how the controls interact, see `references/suno-controls.md`.

## Genre fusion: assign roles, don't stack genres

When the user wants to blend styles, don't mix them evenly; that produces clutter. Assign each influence a *role* in a single sonic ecosystem.

Example: blending an Andean palette with synthwave and a fragile/cinematic vocal:

- **Andean elements** → rhythm foundation + organic identity (panpipes, charango, hand drums)
- **Synthwave** → atmosphere + space (analog pads, arpeggiators, retro reverbs)
- **Cinematic vocal** → emotional core (airy, fragile, harmonically melancholy)
- **Theatrical arrangement** → director layer (dynamic shifts, unexpected textures)

The balance rule: roughly **50% dominant world / 30% secondary identity / 20% signature flavor**. Equal weighting produces unfocused output. Write the hierarchy explicitly in the Style brief: the dominant world first, with the most instrument detail. See `references/genre-fusion.md`.

## Quality control: run this checklist before finalizing

- **Concept**: can the song be described in one sentence? Single emotional core?
- **Structure**: clear arc, distinct section roles, ending stack present?
- **Energy**: verse < pre-chorus < chorus, final chorus = biggest moment, arc written into Style?
- **Style brief**: identity first, instruments have jobs, vocal sentence, one mix line, 250–450 chars, no artist names, no negatives?
- **Exclude**: 3–5 short nouns?
- **Vocal**: identity anchored in Style and major-section cues? Pronunciation risks addressed?
- **Lyrics**: short singable phrases, chorus simple/repetitive/clear, no AI clichés, no per-line tags?
- **Cues**: one per section, ≤3 descriptors, no contradictions?
- **Fusion**: if blending, is one influence dominant with others assigned roles?
- **Settings**: model, Variety, Style Influence, Weirdness, Max Mode, Duration recommended?
- **Limits**: Style ≤1,000, Exclude ≤1,000, Lyrics ≤5,000 characters?
- **Memorability test**: if you stripped everything except the chorus, would the song still have an identity?

If any answer is no, fix it before delivering. The full checklist with scoring is in `references/quality-checklist.md`. To check field lengths and cue counts mechanically, run `scripts/lint_song.py` on the delivered text if a shell is available.

## Field limits

| Field | Limit | Target |
|---|---|---|
| Style | 1,000 characters | 250–450 |
| Exclude | 1,000 characters | 3–5 short items |
| Lyrics (including cues) | 5,000 characters | Whatever the song needs |
| Song length | Up to 8 minutes per generation | |

If Lyrics run long, trim verse cues first, then tighten verse lines before cutting sections. Never compress the chorus or final chorus.

## Output format

Deliver every vocal song in this shape, each field in its own code block so the user can paste it straight into Suno:

1. **Concept** (1–2 sentences: theme, emotion, sonic world in production DNA terms)
2. **Title**
3. **Style** (the producer brief)
4. **Exclude** (comma-separated nouns)
5. **Lyrics** (section headers, short cues, lyrics, ending stack):

   ```
   [Intro: tape hiss, Rhodes alone]

   [Verse 1: close, half-spoken]
   <lyrics>

   [Pre-Chorus: rising]
   <lyrics>

   [Chorus: belted, full band]
   <lyrics>

   ...

   [Instrumental Outro]
   [Hard Stop]
   [End]
   ```

6. **Settings**: model, Variety, Style Influence, Weirdness, Max Mode, Duration, with a one-line rationale (e.g., "v6.1, Variety Off, Style 70%, Weirdness 45%: balanced fusion that lets the Andean motifs morph into the synth bed without losing identity")
7. **Notes** (optional, only if useful): what the bridge is doing, or what to try if the first takes miss.

**Instrumentals** use the same shape without Lyrics: turn on Suno's Instrumental toggle, put the full arrangement in Style, and optionally use the Lyrics box only for section headers and cues.

Don't pad with lengthy explanations of music theory unless asked. Write for someone with musical literacy.

### Optional: generate directly with the Suno MCP

If a Suno MCP connector is available in the session (Suno's official MCP was in beta as of late 2026), offer to send the Title, Style, Exclude, and Lyrics straight to generation after the user approves the song. Generation spends the user's credits, so ask before every call.

## Reference files

- `references/user-profile.md`: optional, user-filled name, background, and standing preferences
- `references/structure-templates.md`: reusable structure templates with v6 cues and the ending stack
- `references/metatag-library.md`: cue vocabulary by emotion, voice, rhythm, dynamics, and production, with evidence labels
- `references/style-dna.md`: production DNA palettes and the Style brief template
- `references/album-construction.md`: macro-level methodology for albums and EPs, plus Voices and Custom Models
- `references/song-breakdown-example.md`: worked example of deconstructing a modern hit into structural principles
- `references/genre-fusion.md`: four-layer blend system, role assignment, balance rules, and failure modes
- `references/suno-controls.md`: v6 models, Variety, Style Influence, Weirdness, Audio Influence, Max Mode, and presets
- `references/quality-checklist.md`: full pre-generation checklist with scoring
- `references/gotchas.md`: failure patterns, plus the v6 failure-mode playbook (degradation, muffled vocals, drift, broken edits)
- `references/lyric-craft.md`: line craft, hooks, AI-cliché ban list, and v6 lyric formatting
- `references/tempo-key.md`: communicating BPM and key, tempo/emotion table, key color reference
- `references/sound-healing-mode.md`: lyric-free sonic environments; also Sleep, Grief, Anxiety, and Guided Meditation
- `references/workout-endurance-mode.md`: running/marathon albums, HIIT, strength, spin, yoga flow, recovery
- `references/focus-work-mode.md`: low-novelty instrumental music for computer work; also Study/Memory and ADHD Task Initiation
- `references/specialty-modes.md`: Ceremony/Ritual, Affirmation/Mantra, Couples/Intimacy, Brand cues, Game loops
- `references/driving-mode.md`: road-safe energy framework, driving situations, the no-siren rule
- `references/kids-family-mode.md`: age bands, lyric rules, structure templates, and prompt formulas for family music
- `scripts/lint_song.py`: checks field lengths, cue counts, per-line tags, inline negatives, and the ending stack
