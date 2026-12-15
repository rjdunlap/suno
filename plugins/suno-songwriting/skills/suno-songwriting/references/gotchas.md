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
> "I was standing on the platform with the rain still running off my coat when the last train pulled away"

**Better:**
> "Rain on my coat / the platform bare /
> The last train gone / I'm still standing there"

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
[Verse 1: soft female vocal, melancholy]
```
One dominant trait + supporting traits, three descriptors at most per cue, and the rest described in the Style brief. On v6, long bracket prose can be sung as lyrics, and cues alone are often ignored. *(Community; the old "3–5 tags per section" rule came from pre-v6 models.)*

## 4. Energy collapse

A common Suno failure: song starts strong, never escalates, feels flat.

**Cause:** the prompt doesn't *write in* the escalation. The model defaults to a flat energy profile if you don't explicitly demand more.

**Fix:** structurally encode escalation, in two places:

1. The Style brief's Arc sentence: "Verses sparse and close, chorus opens to full band, bridge strips to piano and voice, a tom build launches the biggest final chorus."
2. One short cue per section:
   - Verse → `[Verse 1: sparse, close vocal]`
   - Pre-chorus → `[Pre-Chorus: rising, tighter rhythm]`
   - Chorus → `[Chorus: full band, layered vocals]`
   - Final chorus → `[Final Chorus: biggest, ad-libs, doubled harmonies]`

Splitting a long section into two headers also gets it more runtime, and escalating CAPS on stressed words toward the final chorus helps v6 push harder. Don't trust the model to add density on its own; it usually won't.

## 5. Style conflict in fusion

When mixing genres, Suno may default to one dominant style or randomly switch instead of blending.

**Cause:** equal-weighted influences with no hierarchy.

**Fix:** rank influences explicitly. Primary, secondary, tertiary. Give the primary more tags. (See `genre-fusion.md` for the full system.)

## 6. Vocal identity drift

Suno often changes vocal character mid-song unless re-anchored.

**Fix (v6):** anchor the singer in the Style brief, then echo the vocal word in each *major* section's cue:

- Style: "One consistent lead: soft, breathy female vocal, close-miked, steady tone and loudness throughout."
- `[Verse 1: soft female vocal]`, `[Chorus: soft female vocal, belted]`, `[Bridge: soft female vocal, whispered]`

Don't tag every line: per-line vocal tags get sung as lyrics on v6. For a consistent singer across songs, use Voices or a Custom Model (see `album-construction.md`).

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
[Bridge: breakdown, filtered sweep, half-time]
```

and in the Style brief: "the bridge filters down to pads and a half-time pulse before the final chorus returns at full width." You're telling the model: "don't cut, transform." Phrase the transition as a process, not a hard edit.

## 9. The focus trap

Multiple competing emotional threads make a song unfocused.

**Test:** can you state the song's emotional throughline in one sentence? "Longing." "Transformation." "Loss of identity." "Digital spirituality."

If you have three answers, the song needs to be cut down to one before generation.

## 10. Environmental sound effects (FX) — the big one

This is the gotcha most people miss: **Suno often does not interpret FX tags literally**. *(Community, from pre-v6 models; retest on v6.1, which Suno says reads production cues better.)*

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
- Suno settings: Style Influence 70–85%, Weirdness 30–50% (a little latitude helps environmental texture appear)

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
- One short cue per section (≤3 descriptors), no per-line tags, no conflicts ✓
- Negatives in Exclude, not Style ✓
- Ending stack after the last lyric ✓
- Genre influences ranked, not equal-weighted ✓
- Energy escalation written into structure ✓
- Vocal identity in the Style brief and major-section cues ✓
- Pronunciation risks addressed via repetition or simplification ✓
- Environmental sounds written into lyrics, not just FX tags ✓
- Model, Variety, Style Influence, Weirdness, Max Mode, Duration chosen ✓

## 11. Endings that cut off or never stop

v6 often clips the last sung line or loops the outro. Give it a disposable landing zone after the final lyric:

```
[Instrumental Outro]
[Hard Stop]
[End]
```

or `[Fade Out]` then `[End]`. Doubling the final chorus back to back also makes a stronger ending. *(Community, widely confirmed)*

## 12. Things that do nothing on v6

- **Pseudo-parameter blocks** pasted at the top of the lyrics (`[QUALITY: MAX]`, `[Is_MAX_MODE: MAX]`, `///*****///`). v6 strips them. Use the real Max Mode toggle.
- **Invented or quantified tags** like `[2 Bar Rest]` or a line-end `[Electric Guitar]`. Dropped. Describe the part in Style.
- **Inline "no X" in Style.** Unreliable; use the Exclude field.
- **Very short Style prompts.** On v5.5, three genre words got polished output. On v6, under ~50 characters gives flat, unmastered templates. *(Community, widely confirmed)*

## 13. v6 failure-mode playbook

### Second-half degradation ("wet sock" sound)

**Symptom:** the track starts clean, then loses stereo width, cymbals and snares turn grainy or metallic, and the back third sounds muffled. Suno acknowledged it at the v6.1 launch; v6.1 targets it but some users still hear it. *(Official + Community)*

**Fixes, in order:**
1. Keep songs under about 3 minutes, or regenerate the back half with **Extend** from around 1:30–2:00.
2. Turn on **Max Mode** (helps for some users, not all).
3. **Studio stem re-export** (Premier): open the song in Studio with stems, mute the main track, and export the summed stems. This sidesteps the degraded master bus.
4. In a DAW: step the bass and low-mids down about 2 dB per minute across the back half.

### Muffled or buried vocals

**Symptom:** vocal sits behind boomy low-mids and heavy reverb. *(Community, widely confirmed)*

**Fixes:**
1. Style: "dry close-miked lead vocal, vocal-forward mix, short room only." Exclude: "long hall reverb, washed vocals."
2. Try v6.1, which Suno says has clearer vocals.
3. **Vocal rescue Cover:** extract the lead vocal stem, Cover it as a dry a cappella (Audio Influence ~75%, Variety Off, Max Mode on), and recombine in a DAW.
4. Stem EQ starting point: −3 dB around 350 Hz (mud), +2.5 dB around 3.5 kHz (diction), +1.5 dB high shelf around 11 kHz (air).

### Genre drift to generic pop

**Fixes:** spell out instrument jobs in Style; raise Style Influence to 85–95%; drop Weirdness under 30%; try v6.1-wild for rock and folk; seed the generation with your own audio or MIDI; or train a Custom Model on 6+ of your own tracks in the target sound.

### Flat delivery, same intensity everywhere

**Fixes:** write the Arc sentence in Style; split long sections into two headers; escalate CAPS on stressed words toward the final chorus; stretch vowels on held notes.

### Edits that don't stick

Replace Section and Edit Lyrics on v6 sometimes ignore the new words or leave volume and timbre seams. Natural-language chat edits work for small surgical changes but are unreliable for structure. **Extend** is the most dependable repair. Always compare against the original before keeping an edit. *(Community, widely confirmed)*

### Remastering old songs into v6

Remaster rarely improves pre-v6 tracks and often flattens them. If you try it, clear the Style box first so v6 doesn't fight the old prompt. *(Community)*

## The real secret

Great Suno tracks aren't written like songs. They're written like **performance blueprints for an imaginary band**. You're simultaneously playing composer, producer, vocalist, and sound designer. Every gotcha above is a reminder that the model needs *direction* in places where a human band would just make musical decisions on instinct.
