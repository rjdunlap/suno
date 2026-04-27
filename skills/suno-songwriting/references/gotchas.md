# Common Suno Gotchas

The failure patterns that separate decent Suno tracks from intentional, cinematic ones. Most aren't music theory issues — they're about how AI interprets language, rhythm, and ambiguity.

## 1. Pronunciation control

Suno reads lyrics phonetically. Stylized spelling and exotic words misfire.

**Bad:**
- `n3øn k0ndør dr3ams` → mispronounced or sung as a glitch
- `yuh / ya / yeahhh` → inconsistent delivery
- Unfamiliar place names, fictional terms, or non-English words → assume mispronunciation unless the model has context

**Fix:**
- Use natural standard spelling for core lyrics
- Use brackets for performance intent, not spelling tricks: `[Slow Enunciation]`, `[Whispered]`
- For unfamiliar words, *repeat them in context*: "the condor, the condor, the condor in the sky" teaches pronunciation better than any phonetic spelling

Repetition is the most reliable pronunciation control.

## 2. Syllable fit

Suno doesn't "feel" phrasing — it fits syllables into rhythm grids. Lines with too many syllables get rushed or slurred.

**Bad:**
> "I was walking through the echoes of the mountains and the digital sky"

**Better:**
> "I walk through echoes / of mountain stone /
> Digital skies / I call my own"

Write like a vocalist, not a writer. Short phrases sing cleanly. If you have prose-like lines, break them at natural breath points before generation.

## 3. Tag overload

The instinct is "more tags = more control." It's wrong.

**Bad:**
```
[Melancholy][Happy][Aggressive][Soft][Ambient][Hard][Epic][Calm]
```
Result: unstable tone. The model can't prioritize.

**Better:**
```
[Melancholy]
[Cinematic]
[Soft Female Vocal]
```
One dominant trait + supporting traits. Three to five tags per section is the sweet spot. Past that, you're adding noise.

## 4. Energy collapse

A common Suno failure: song starts strong, never escalates, feels flat.

**Cause:** the prompt doesn't *write in* the escalation. The model defaults to a flat energy profile if you don't explicitly demand more.

**Fix:** structurally encode escalation:

- Verse → `[Minimal Beat][Sparse]`
- Pre-chorus → `[Build][Rising Melody][Tighter Rhythm]`
- Chorus → `[Full Instrumentation][Layered Vocals]`
- Final chorus → `[Maximum Energy][Adlibs][Doubled Harmonies]`

Each section explicitly signals the next level up. Don't trust the model to add density on its own — it usually won't.

## 5. Style conflict in fusion

When mixing genres, Suno may default to one dominant style or randomly switch instead of blending.

**Cause:** equal-weighted influences with no hierarchy.

**Fix:** rank influences explicitly. Primary, secondary, tertiary. Give the primary more tags. (See `genre-fusion.md` for the full system.)

## 6. Vocal identity drift

Suno often changes vocal character mid-song unless re-anchored.

**Fix:** repeat vocal identity cues in every major section:

- `[Soft Female Vocal]` in Verse 1
- `[Soft Female Vocal]` in Verse 2
- `[Soft Female Vocal][Belted]` in Chorus

Think of it as "casting the same singer again and again." If you only specify the vocal once, the model will drift.

## 7. Static emotional descriptions

**Bad:**
> "This song is about sadness"

**Better:**
> "This song starts intimate, grows unstable, collapses into acceptance"

Emotion needs to *move*. A static mood produces a static song. Always write the emotional arc, not the emotional state.

## 8. Transition failures

Suno struggles most with sudden jumps, genre switches, and bridge transitions. Default `[Bridge]` tag is usually not enough.

**Fix:** write bridging instructions that describe transformation:

```
[Bridge]
[Breakdown][Slow Harmonic Shift][Atmospheric Transition][Filtered Synth Sweep]
```

You're telling the model: "don't cut — transform." Phrase the transition as a process, not a hard edit.

## 9. The focus trap

Multiple competing emotional threads make a song unfocused.

**Test:** can you state the song's emotional throughline in one sentence? "Longing." "Transformation." "Loss of identity." "Digital spirituality."

If you have three answers, the song needs to be cut down to one before generation.

## 10. Environmental sound effects (FX) — the big one

This is the gotcha most people miss: **Suno often does not interpret FX tags literally**.

- `[Soft Wind FX]` alone → typically nothing
- `[Ocean Waves FX]` alone → typically nothing
- `[Rain]` alone → unreliable

The model treats bracketed FX labels as mood cues and frequently ignores them.

**What actually works:** semantic context in the lyrics.

- "The sea is breathing slowly beneath the sky" → ocean texture appears
- "Wind moves through silence" → environmental wind layer
- "Rain falls on the rooftop tonight" → rain texture
- "The fire crackles in the dark" → fire ambience

Suno is trained on descriptive audio metaphors more than on production tags. If you want environmental sound, write it descriptively into the lyrics. Reinforce with mood-aligned atmospheric tags (`[Ambient Texture]`, `[Wide Reverb]`, `[Spatial]`, `[Wave-Like Rhythm]`) — but the lyrics carry the actual triggering signal.

### Example: ocean ambience

Don't rely on `[Ocean FX]`. Instead:

- Lyrics: "The sea is breathing slowly beneath the sky / I drift where the daylight hides"
- Tags: `[Ambient Ocean Texture][Low Synth Pad][Wide Reverb][Spatial][Wave-Like Rhythm]`
- Suno parameters: Style Influence 0.55–0.7, Weirdness 0.5–0.65 (mid-range gives best chance of environmental synthesis)

### Success indicators
After generation, check for:
- Actual wave-like or environmental textures (not just synth pads with no motion)
- "Wet" / spacious reverb
- Pacing that mimics the described environment

### Failure indicators
- Generic ambient pad with no environmental texture
- No spatial/water/wind feeling
- Standard chill-beat instrumentation

If the generation fails, strengthen the lyrical context (more descriptive lines about the environment) rather than adding more FX tags.

## Quick pre-generation pass

Before hitting generate:

- Clear emotional arc, not a static mood ✓
- Syllable-friendly singable lyrics ✓
- 3–5 intentional tags per section, no conflicts ✓
- Genre influences ranked, not equal-weighted ✓
- Energy escalation written into structure ✓
- Vocal identity tag repeated in every section ✓
- Pronunciation risks addressed via repetition or simplification ✓
- Environmental sounds written into lyrics, not just FX tags ✓
- Style Influence and Weirdness values chosen ✓

## The real secret

Great Suno tracks aren't written like songs. They're written like **performance blueprints for an imaginary band**. You're simultaneously playing composer, producer, vocalist, and sound designer. Every gotcha above is a reminder that the model needs *direction* in places where a human band would just make musical decisions on instinct.
