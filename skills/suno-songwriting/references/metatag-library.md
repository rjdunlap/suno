# Metatag Library

Working vocabulary for Suno section cues and Style briefs, organized by what it controls.

## How to use this on v6

- **Most of these words work best inside the Style brief**, written into sentences ("brushed drums, walking upright bass, breathy female vocal"). v6 follows the Style field more reliably than bracket descriptors.
- **In the lyrics, use one short cue per section**, three descriptors at most: `[Chorus: belted, layered vocals, full band]` or a header line followed by `[Belted, layered vocals, full band]`.
- **Never tag individual lines.** Per-line tags get sung as lyrics on v6.
- **Evidence:** structure headers (`[Intro]`, `[Verse]`, `[Pre-Chorus]`, `[Chorus]`, `[Bridge]`, `[Outro]`, `[Guitar Solo]`, `[Instrumental Outro]`, `[Hard Stop]`, `[End]`, `[Fade Out]`) are widely confirmed on v6. Descriptor words inside brackets are suggestions; v6.1 reads them better than v6, but test before relying on one. Suno publishes no official tag list.

## Structure and ending tags (confirmed)

`[Intro]` `[Verse 1]` `[Pre-Chorus]` `[Chorus]` `[Post-Chorus]` `[Bridge]` `[Final Chorus]` `[Breakdown]` `[Drop]` `[Instrumental Break]` `[Guitar Solo]` `[Outro]` `[Instrumental Outro]` `[Fade Out]` `[Hard Stop]` `[End]`

**Default ending stack** after the last lyric: `[Instrumental Outro]` `[Hard Stop]` `[End]`.

## Duets and multiple voices

v6.1 switches duet voices more reliably than v6. *(Official)*

- Name both singers in the Style brief: "Duet: warm male baritone and bright female alto, trading verses, harmonizing on the chorus."
- Label sections by singer: `[Verse 1: male vocal]`, `[Verse 2: female vocal]`, `[Chorus: both, harmonized]`.
- Keep each singer to whole sections or whole lines; switching mid-line is unreliable.

## Emotion / mood

`[Melancholy]` `[Euphoric]` `[Tender]` `[Restless]` `[Hopeful]` `[Wistful]` `[Defiant]` `[Yearning]` `[Bittersweet]` `[Ominous]` `[Triumphant]` `[Contemplative]` `[Anxious]` `[Sensual]` `[Detached]` `[Reverent]` `[Playful]` `[Brooding]`

## Voice / vocal style

### Identity
`[Male Vocal]` `[Female Vocal]` `[Androgynous Vocal]` `[Choir]` `[Children's Choir]`

### Texture
`[Soft]` `[Breathy]` `[Raspy]` `[Smooth]` `[Airy]` `[Warm]` `[Nasal]` `[Husky]` `[Pure-Toned]`

### Register / delivery
`[Falsetto]` `[Belted]` `[Whispered]` `[Spoken Word]` `[Rapped]` `[Sung-Rap Hybrid]` `[Half-Sung]`

### Processing
`[Auto-Tuned]` `[Vocoder]` `[Distorted Vocal]` `[Pitched-Up Vocal]` `[Pitched-Down Vocal]` `[Doubled Vocal]` `[Harmonized]` `[Layered Vocals]` `[Telephone EQ]` `[Reverb-Drenched]` `[Dry Vocal]`

### Performance dynamics
`[Adlibs]` `[Vocal Runs]` `[Vibrato]` `[Vocal Fry]` `[Crackling Voice]`

## Rhythm / groove

`[Syncopated]` `[Straight Eighths]` `[Swing Feel]` `[Half-Time Feel]` `[Double-Time]` `[Driving 4-on-the-Floor]` `[Trap Hi-Hats]` `[Boom Bap]` `[Shuffle]` `[Polyrhythmic]` `[Off-Beat Snare]` `[Pocket Groove]`

## Dynamics / structural cues

`[Build]` `[Drop]` `[Breakdown]` `[Riser]` `[Crash]` `[Stripped Back]` `[Full Instrumentation]` `[Sparse]` `[Dense Mix]` `[Sudden Stop]` `[Fade In]` `[Fade Out]` `[Crescendo]` `[Decrescendo]` `[Tag Out]`

## Production / mix character

### Drums
`[Live Drums]` `[Programmed Drums]` `[808 Bass]` `[Trap Drums]` `[Brushed Drums]` `[Reverb Drums]` `[Gated Reverb Drums]` `[Lo-Fi Drums]` `[Tight Kit]`

### Bass
`[Sub Bass]` `[Walking Bass]` `[Slap Bass]` `[Synth Bass]` `[Upright Bass]` `[Distorted Bass]`

### Synths / keys
`[Analog Synth]` `[Bright Synth]` `[Warm Pads]` `[Filtered Synth]` `[Sidechained Pads]` `[Rhodes]` `[Wurlitzer]` `[Mellotron]` `[DX7 Bells]` `[Mini Moog Lead]`

### Guitars
`[Electric Guitar]` `[Acoustic Guitar]` `[Clean Tone]` `[Crunch Tone]` `[Distorted Guitar]` `[Reverb-Soaked Guitar]` `[Tremolo Guitar]` `[Slide Guitar]` `[Nylon Strings]`

### Mix character
`[Tape Saturation]` `[Lo-Fi]` `[Hi-Fi]` `[Vinyl Crackle]` `[Wide Stereo]` `[Mono Mix]` `[Compressed]` `[Wet Mix]` `[Dry Mix]` `[Sidechain Pumping]`

### Atmosphere
`[Atmospheric Pad]` `[Ambient Texture]` `[Field Recording]` `[Tape Hiss]` `[Room Tone]` `[Cinematic]`

## Era markers

Use these to anchor the production in a period without naming artists:

- `[Late-80s Production]` — gated reverb drums, DX7 bells, glossy synths, big choruses
- `[Early-90s Hip-Hop]` — sampled loops, boom bap drums, vinyl crackle
- `[Mid-90s R&B]` — Rhodes keys, smooth bass, layered harmonies, swung 16ths
- `[Late-90s Trip-Hop]` — slow tempo, dusty drums, melancholy strings, half-spoken vocal
- `[Early-2000s Pop]` — clean digital production, layered backing vocals, bright snares
- `[Mid-2010s EDM]` — sidechained pads, festival drops, supersaw leads
- `[Late-2010s Trap-Pop]` — trap hi-hats, melodic vocals, sparse arrangements
- `[Modern Bedroom Pop]` — lo-fi textures, reverb-drenched vocals, mid-tempo, intimate
- `[Synthwave]` — gated reverb, analog synth bass, arpeggiated leads, mid-80s aesthetic

## Style / genre umbrellas

Useful as a top-level frame, but always pair with specific production tags above:

`[Indie Folk]` `[Bedroom Pop]` `[Synthwave]` `[Trap]` `[Boom Bap]` `[Neo-Soul]` `[Trip-Hop]` `[Ambient]` `[Post-Rock]` `[Dream Pop]` `[Shoegaze]` `[Lo-Fi Hip-Hop]` `[Future Bass]` `[Garage]` `[Drum and Bass]` `[Bossa Nova]` `[Country]` `[Americana]` `[Gospel]` `[Soul]` `[Funk]`

## Composition tips

- **One sonic world per song.** Don't mix `[Synthwave]` and `[Boom Bap]` unless the contrast itself is the concept.
- **Three descriptors per cue is plenty.** More than that and the model can't prioritize, and long cues can be sung.
- **Cue the change, not the same.** If Verse 2 is identical to Verse 1, the model will repeat. Swap a cue word (`added layers`, `doubled vocal`, `more urgent`) to signal evolution.
- **Bridge is for contrast.** Use a tag that's clearly different from the verse and chorus tags — vocal change, breakdown, key shift, instrumentation swap.
