---
name: suno-songwriting
description: Write structurally sound, performance-ready songs for Suno AI — with intentional sections, energy curves, vocal direction, and metatags that tell the model how to perform the track. Use this skill whenever the user wants to write a song, generate Suno prompts/lyrics, design a chorus or hook, plan a song structure (verse/pre-chorus/chorus/bridge), build out a full album or EP concept, or rebuild "something like [a reference track]" without copying it. Trigger on any mention of Suno, song lyrics, songwriting, song structure, metatags, choruses, bridges, hooks, verses, or building songs in a particular style or genre — even casual asks like "help me write a song about X" or "I want something that sounds like late-90s trip-hop."
---

# Suno Songwriting

Help Robert write songs that are designed to be *performed* by Suno, not just read. The job is to encode structure, energy, and sonic identity into the prompt so the model has clear instructions for how each section should sound.

## Style prompts: production DNA, not artist names

**Never name artists** in style prompts or in suggestions/offers about what a song could sound like. This applies both to the metatags that go into Suno *and* to how you describe options to Robert in chat.

Instead of "in the style of [Artist]," describe the production DNA:

- **Instruments**: e.g., "Rhodes electric piano, upright bass, brushed drums, muted trumpet"
- **Vocal style**: e.g., "breathy female vocal, intimate close-mic, slight rasp on belted notes"
- **Mix character**: e.g., "tape saturation, wide reverb, sidechained pads, dry vocal up front"
- **Era / production hallmarks**: e.g., "late-80s gated reverb drums, glossy DX7 synth bells, 16th-note hi-hat programming"

This produces better Suno output and avoids pinning the song to a specific artist's catalog.

## The mindset: songs are *performance instructions*

Most people write Suno prompts like they're writing lyrics on a page. The way to get great output is to think of every section as a job with a sound, an emotion, and an energy level — and then encode that with metatags.

Three principles drive everything:

1. **Contrast is what makes a song feel alive.** Verse → chorus, low → high, sparse → dense. If everything sounds the same, the song goes flat.
2. **Repetition + variation, balanced.** Repeat enough to stick; vary enough to stay interesting. Verse 2 should follow Verse 1's shape but never be identical.
3. **The chorus must pay off what the verse builds.** If the chorus doesn't feel like release, the song feels unsatisfying — no matter how good the lyrics are.

## Mode selection

Before starting, check what kind of track Robert wants. **Mode selection overrides all defaults** — structure, tempo, vocal use, density, and excluded styles all follow the mode.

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

## Default workflow

When Robert asks for a song, work through these steps in order. Don't skip ahead to lyrics.

### 1. Lock the concept

Before any structure or lyrics, pin down:
- **Theme** — what is the song actually about? (one sentence)
- **Emotional target** — what should the listener feel at the end? (e.g., melancholy-but-resolved, euphoric, restless)
- **Perspective** — first person introspective? Storytelling about someone else? Abstract/imagistic?

If Robert is vague ("write me a song about my daughter"), ask one or two pointed questions to narrow it. Don't guess. If he's specific but the **emotional target is missing** ("write a song about my daughter's first day of kindergarten") — that's specific enough to proceed on structure, but ask the one missing question: *"What should the listener feel at the end — nostalgic, proud, bittersweet?"* One question max; don't pile on.

### 2. Choose the production DNA

Pick the sonic world. See `references/style-dna.md` for a menu of production palettes you can mix and match (instruments, vocal styles, mix character, era markers). Always describe in DNA terms, never with artist names.

When BPM and key matter — which they do for ballads, devotional music, fusion, and anything with a specific body-feel target — pick them here. See `references/tempo-key.md` for a tempo/emotion table, key color reference, and how to communicate both to Suno reliably.

### 3. Pick a structure

The default structure that works for ~80% of songs:

**Intro → Verse 1 → Pre-Chorus → Chorus → Verse 2 → Pre-Chorus → Chorus → Bridge → Final Chorus → Outro**

Variations worth knowing:
- **Drop-based** (electronic/modern pop): replace or supplement chorus with `[Drop]` section
- **Ballad / minimalist**: drop the pre-chorus, lean harder on dynamics
- **Hook-first**: lead with the chorus, then verse — useful when the hook is the whole identity

For deeper structural options and full templates, see `references/structure-templates.md`.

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

If two adjacent sections have the same energy, the song will feel flat there. **Rule: if Robert's requested structure would produce two adjacent same-energy sections, flag it before writing lyrics and suggest a fix** — e.g., adding a pre-chorus, splitting a long verse, or compressing two similar sections into one stronger one. Never silently accept a flat adjacency.

### 5. Write lyrics to fit *function*, not just meaning

Each section has a job:

- **Verse 1**: "What's happening?" — set scene, more words, narrative
- **Verse 2**: "Why does it matter?" — deepen or complicate, don't repeat Verse 1
- **Pre-Chorus**: "Tension rising" — shorter lines, building urgency
- **Chorus**: "What do I feel?" — simplest, most repetitive, emotionally clearest
- **Bridge**: "What changed / what did I realize?" — new angle, new image, new perspective
- **Outro**: closure or fade

Memorability beats complexity in choruses. Short lines, repetition, rhythmic symmetry.

For the craft moves that produce vivid, singable, non-generic lyrics — concrete imagery, internal rhyme, anchored abstraction, bridge revelation, replacing cliché with physical consequence — see `references/lyric-craft.md`.

### 6. Encode with metatags

This is the step that separates pro Suno output from mediocre output. Every section should have tags that tell the model *how* to perform it:

- **Emotion**: `[Melancholy]`, `[Euphoric]`, `[Tender]`, `[Restless]`
- **Voice**: `[Soft Male Vocal]`, `[Breathy Female Vocal]`, `[Falsetto]`, `[Belted]`, `[Whispered]`
- **Rhythm/groove**: `[Syncopated]`, `[Half-Time Feel]`, `[Driving 4-on-the-Floor]`
- **Dynamics**: `[Build]`, `[Drop]`, `[Breakdown]`, `[Layered Vocals]`, `[Adlibs]`
- **Production**: `[Tape Saturation]`, `[Filtered Synth]`, `[Sidechained Pads]`, `[Live Drums]`

For a fuller working metatag library, see `references/metatag-library.md`.

### 7. Cohesion check before delivering

Before sending the final prompt to Robert, sanity-check:
- Does the chorus feel earned by what came before it?
- Is there real emotional progression from V1 → V2 → bridge → final chorus?
- Do adjacent sections actually contrast?
- Does the production DNA stay consistent (one sonic world, not a genre buffet)?

## "Make me something like [reference]" — the rebuild process

When Robert references a track or vibe, **don't imitate the surface, extract the patterns**. The rule of thumb is roughly **60–70% style familiarity, 30–40% originality**. Too close = feels copied. Too different = loses the vibe.

Process:

1. **Deconstruct** the reference into:
   - Sonic DNA (tempo feel, rhythm style, instrumentation)
   - Vocal identity (texture, register, delivery)
   - Lyric patterns (line length, repetition, themes, perspective)
   - Structural blueprint (does it have a pre-chorus? Is the chorus immediate? Is there a drop instead of a chorus?)
   - Energy curve (where it builds, peaks, strips down)

2. **Abstract** the specifics into principles. Not "use that melody" but "rising melodic phrasing in the pre-chorus" or "repetitive 4–6 syllable hook." This is the step most people skip — and it's what prevents the result from feeling like a knockoff.

3. **Rebuild** with new content following the abstracted rules: new chord vibe, new melody shape, new lyrics — but the same energy curve and emotional arc.

4. **Translate to metatags** in production DNA terms (no artist names — see top of skill).

When presenting options to Robert, describe each option's sonic DNA — never compare to a named artist.

## Album / EP construction

When Robert wants to build a multi-track project, songwriting moves to the macro level. The album isn't a playlist; it's one emotional system split into N perspectives. Three common modes:

- **Narrative** — story progresses track to track (setup → escalation → resolution)
- **Emotional arc** — feeling progression without literal story (e.g., denial → grief → acceptance)
- **Vibe / world-building** — each track is a "scene" in a consistent sonic environment

Key levers: opener (defines sound world), early singles (accessible hooks), deep cuts (depth/experimentation), climax track (peak emotion or energy), outro (closure). Track *order* changes meaning — placing a sad song first vs. eighth tells a different story with the same audio.

For full album-building methodology, see `references/album-construction.md`.

## Suno-specific operational rules

These are about how Suno *interprets* your prompt, not about songwriting craft. They apply to every track.

### Pronunciation: write for performance, not the page

Suno reads lyrics phonetically. Stylized spellings and exotic words misfire:

- `n3øn k0ndør` → mispronounced
- `yuh / ya / yeahhh` → inconsistent delivery
- Andean words, fictional names, place names → assume mispronunciation unless reinforced

**Fix**: use standard spelling and reinforce unfamiliar words through repetition in context. "The condor, the condor, the condor in the sky" teaches pronunciation better than any spelling hack. Use bracketed tags like `[Slow Enunciation]` or `[Whispered]` to guide *delivery*, not to fix spelling.

### Syllable fit: write like a vocalist

Suno fits syllables into rhythm grids — it doesn't "feel" phrasing. Long lines get rushed or slurred.

- Bad: "I was walking through the echoes of the mountains and the digital sky"
- Better: "I walk through echoes / of mountain stone / Digital skies / I call my own"

Short phrases sing better. If Robert hands you long-form text to set, break it into singable phrases before generation.

### Tag discipline: less is more

More metatags ≠ more control. Stacking conflicting moods (`[Melancholy][Happy][Aggressive][Soft][Epic][Calm]`) destabilizes the output.

**Rule**: 3–5 tags per section, with one dominant trait and the rest supporting. If you find yourself adding a 6th tag, delete two.

### Vocal identity must be re-anchored

Suno tends to drift in vocal character mid-song unless cued repeatedly. Repeat the vocal identity tag in every major section — `[Soft Female Vocal]` in Verse 1, again in Verse 2, again in the chorus. Treat it like recasting the same singer for every section.

### Energy escalation must be written in

Default Suno output tends toward energy collapse — strong start, flat middle, no climax. The fix is structural: the *lyrics* and *metatags* have to escalate explicitly. Don't expect the model to add density on its own. Write sparser verses, fuller pre-chorus, denser chorus, fullest final chorus — with tags reinforcing each step (`[Minimal]` → `[Build]` → `[Full Instrumentation]` → `[Layered Vocals][Adlibs]`).

### Transitions need explicit instructions

Bridge transitions, breakdowns, and genre shifts are where Suno fails most often. Tell the model what kind of transition you want:

```
[Bridge]
[Breakdown][Slow Harmonic Shift][Atmospheric Transition]
```

Phrase it as transformation, not a cut.

### Environmental / FX sounds: lyrics beat tags

This one matters: tags like `[Soft Wind FX]`, `[Ocean Waves FX]`, `[Rain]` are **unreliable**. Suno often treats FX brackets as mood cues and ignores them. What actually works is **semantic context in the lyrics**.

- `[Soft Wind FX]` alone → usually nothing
- "The sea is breathing slowly beneath the sky" → ocean texture appears
- "Wind moves through silence" → environmental wind layer

If Robert wants environmental sound design, write it into the lyrics descriptively. Reinforce with mood-aligned tags like `[Ambient Texture]`, `[Wide Reverb]`, `[Spatial]`, `[Wave-Like Rhythm]`. The combination of descriptive lyrics + atmospheric tags is what triggers environmental synthesis.

For a full catalog of Suno failure patterns — including additional pronunciation edge cases, the focus trap, static emotional descriptions, and generation failure indicators — see `references/gotchas.md`.

## Suno control parameters: Style Influence and Weirdness

These two sliders are not lyrics or metatags — they're how Suno interprets the whole prompt. Always recommend values when delivering a track to Robert.

### Style Influence — how strictly Suno follows the genre

| Value     | Behavior                                       | Use when                                          |
|-----------|------------------------------------------------|---------------------------------------------------|
| 0.2–0.4   | Loose, original, drifts                        | Pure experimentation                              |
| 0.5–0.7   | Balanced — recognizable + creative             | **Default for most work**, especially fusion      |
| 0.8–1.0   | Strict genre replication                       | Pure-genre tracks, album consistency              |

For fusion or hybrid styles, **0.45–0.65** is the sweet spot. Too high and one influence dominates and the fusion collapses. Too low and there's no anchoring identity.

### Weirdness — how far Suno deviates from musical convention

| Value     | Behavior                                       | Use when                                          |
|-----------|------------------------------------------------|---------------------------------------------------|
| 0.0–0.3   | Safe, predictable, conventional                | Radio-leaning pop, clean genre exercises          |
| 0.3–0.6   | Controlled experimentation                     | **Default for art-pop, cinematic, fusion**        |
| 0.6–1.0   | Nonlinear, strange timbres, harmonic surprise  | Avant-garde, dream logic, intentional instability |

### Default recommendations

- **Standard pro track**: Style Influence 0.5–0.7, Weirdness 0.4–0.65
- **Fusion / hybrid**: Style Influence 0.45–0.6, Weirdness 0.5–0.75
- **Ambient / devotional / sound healing**: Style Influence 0.6–0.75, Weirdness 0.3–0.5 (consistency matters more than surprise)

For deeper guidance on parameter combinations and tradeoffs, see `references/suno-controls.md`.

## Genre fusion: assign roles, don't stack genres

When Robert wants to blend styles, don't mix them evenly — that produces clutter. Instead, assign each influence a *role* in a single sonic ecosystem.

Example: blending an Andean palette with synthwave and a fragile/cinematic vocal:

- **Andean elements** → rhythm foundation + organic identity (panpipes, charango, hand drums)
- **Synthwave** → atmosphere + space (analog pads, arpeggiators, retro reverbs)
- **Cinematic vocal** → emotional core (airy, fragile, harmonically melancholy)
- **Theatrical arrangement** → director layer (dynamic shifts, unexpected textures)

The balance rule: roughly **50% dominant world / 30% secondary identity / 20% signature flavor**. Equal weighting produces unfocused output.

Write the hierarchy explicitly when prompting. For deeper fusion methodology including the four-layer blend system (rhythm / harmony / vocal / arrangement) and common failure modes, see `references/genre-fusion.md`.

## Quality control: run this checklist before finalizing

Before sending a Suno-ready prompt to Robert, sanity-check:

- **Concept**: can the song be described in one sentence? Single emotional core?
- **Structure**: clear arc, distinct section roles, energy curve increases over time?
- **Energy**: verse < pre-chorus < chorus, final chorus = biggest moment?
- **Vocal**: identity tags repeated across sections? Pronunciation risks addressed?
- **Lyrics**: short singable phrases, chorus is simple/repetitive/clear?
- **Tags**: 3–5 per section, dominant + supporting, no contradictions?
- **Fusion**: if blending, is one influence dominant with others assigned roles?
- **Parameters**: Style Influence and Weirdness values recommended?
- **Transitions**: bridge has an explicit transformation cue?
- **Memorability test**: if you stripped everything except the chorus, would the song still have an identity?

If any answer is no, fix it before delivering. Full version of this checklist with scoring is in `references/quality-checklist.md`.

## Prompt length: stay under the limit

Suno has a practical prompt length limit — roughly **1,500 characters** for best results (longer prompts get truncated or behave unpredictably). For a full 9-section song with rich metatags this fills up fast.

If the prompt is running long: trim non-essential body tags first (e.g., production texture tags on middle verses), then tighten lyric lines before cutting sections. Never compress the chorus or final chorus — those carry the most weight per character.

## Output format

When delivering a song to Robert, structure the response as:

1. **Concept summary** (1–2 sentences: theme, emotion, sonic world — described as production DNA, no artist names)
2. **The Suno prompt** in a code block, with metatags inline above each section, like:

   ```
   [Intro]
   [Atmospheric Pad][Tape Hiss][No Vocal]

   [Verse 1]
   [Soft Male Vocal][Minimal Beat][Intimate]
   <lyrics here>

   [Pre-Chorus]
   [Build][Rising Melody]
   <lyrics here>

   ...
   ```

3. **Suggested Suno parameters** — Style Influence and Weirdness values, with a one-line rationale (e.g., "0.55 / 0.6 — balanced fusion, lets the Andean motifs morph into the synth bed without losing identity")

4. **Brief notes** (optional, only if useful) on what the bridge is doing or why a particular metatag was chosen — keep it short.

Don't pad with lengthy explanations of music theory unless Robert asks. He has musical literacy from playing clarinet and is building intentional sound practices — write for someone who gets it.

## Reference files

- `references/structure-templates.md` — full reusable structure templates including the Suno-optimized skeleton, drop-based variants, and minimalist forms
- `references/metatag-library.md` — working library of metatags organized by emotion, voice, rhythm, dynamics, and production
- `references/style-dna.md` — production DNA palettes (instruments, vocal styles, mix character, era markers) with no artist names
- `references/album-construction.md` — macro-level methodology for designing albums and EPs as coherent systems
- `references/song-breakdown-example.md` — worked example of deconstructing a modern hit into structural principles you can rebuild from
- `references/genre-fusion.md` — four-layer blend system, role assignment, balance rules, and failure modes for hybrid genres
- `references/suno-controls.md` — Style Influence and Weirdness deep-dive: ranges, combinations, tradeoffs, and presets
- `references/quality-checklist.md` — full pre-generation quality control checklist with scoring system
- `references/gotchas.md` — pronunciation, syllable fit, FX triggering, vocal drift, and other common Suno failure patterns
- `references/lyric-craft.md` — how to write lines that are actually good: line length, internal rhyme, image vs. statement, anchored abstraction, bridge revelation, cliché replacement
- `references/tempo-key.md` — how to communicate BPM and key to Suno, tempo/emotional tendency table, key color reference, sound-healing templates
- `references/sound-healing-mode.md` — lyric-free sonic environments: environment phases, four control layers, density arc, example prompts; also covers Sleep, Grief, Anxiety, and Guided Meditation sub-modes
- `references/workout-endurance-mode.md` — physiological sequencing for running/marathon albums, HIIT, strength, spin, yoga flow, and recovery; BPM-to-effort mapping, wall-breaker section, marathon album blueprint
- `references/focus-work-mode.md` — low-novelty instrumental music for computer work, coding, writing; task-type selector, BPM and key guide; also covers Study/Memory and ADHD Task Initiation sub-modes
- `references/specialty-modes.md` — compact mode reference for Ceremony/Ritual, Affirmation/Mantra, Couples/Intimacy, Brand/Commercial cues, and Game loops
- `references/driving-mode.md` — road-safe energy framework: 7 driving situations, BPM/key guides, the no-siren rule, driving album blueprint, all-purpose prompt
- `references/kids-family-mode.md` — full framework for family music: age bands (0–3, 3–6, 6–10, whole-family), lyric craft rules, structure templates, production guidelines, Suno prompt formulas by sub-type
