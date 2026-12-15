# Style DNA Palettes

Production DNA descriptions you can use as starting points. **Never reference artists** — describe instruments, vocal style, mix character, and era. Mix and match elements across palettes; these aren't rigid presets.

## Why production DNA, not artist names

Naming an artist anchors the song to that artist's specific catalog and personality, which (a) limits what Suno produces and (b) tends toward imitation. Production DNA gives the model the *ingredients* and lets the song be its own thing.

When offering the user options, describe each one in DNA terms: "intimate folk — fingerpicked nylon-string guitar, breathy close-mic vocal, room-tone reverb" rather than "folk like [Artist]."

## From palette to Style brief (v6)

A palette is a list of ingredients. Suno v6 works better when you turn it into a short **producer brief**: plain sentences ordered Identity → Pulse → Players → Performance → Arc → Mix → Constraints, 250–450 characters.

**Template:**

```
[Genre + subgenre], [BPM] BPM, [key]. [Drum/groove sentence with a verb]. [Each instrument and its job]. [Lead vocal identity, and how it changes by section]. [Arc: what strips down, what builds, where the peak is]. [One mix line for vocal placement and space]. [Consistency note.]
```

**Example (intimate bedroom folk):**

```
Intimate bedroom folk, 76 BPM, G major. Brushed snare barely there, mostly felt. Fingerpicked nylon guitar carries the song, upright bass enters in the first chorus, pedal steel answers the last lines. Close, breathy female lead, half-whispered in verses, opening up in choruses. Bridge drops to guitar and voice, final chorus adds doubled vocal. Dry close-miked vocal up front, small room reverb. Keep vocal tone steady throughout.
```

**Default vocal mix line.** v6 often buries the vocal. Unless the style calls for a wet vocal (shoegaze, ambient, trip-hop), include a line like: *"Dry close-miked lead vocal, vocal-forward mix, short room only."* *(Community)*

**Give instruments verbs, not just names.** v6 thins out arrangements it isn't told to keep busy. Describe what each part *does*:

| Instead of | Write |
|---|---|
| electric guitars | interlocking melodic leads, driving power chords |
| aggressive drums | relentless drums, active fills, ghost notes, ride bell accents |
| bass guitar | active melodic bassline countering the guitar riff |
| banjo and fiddle | rolling three-finger banjo, fiddle trading breaks with the mandolin |
| synths | arpeggiated analog lead climbing each bar, sustained pad underneath |
| horns | stabbing brass on the offbeats, saxophone answering each vocal line |

If verses keep thinning out when they shouldn't, add: *"full-band energy throughout, active bass and drums under every verse."*

**Describe the vocal by register, texture, and delivery**, not only gender: "mature low-mid male, gritty chest voice, raspy melodic cleans" or "light airy falsetto, breathy and close-mic, doubled on the hook." If a female vocal turns operatic when you want rock, name the chest voice and the rock delivery directly.

**Production clause: name the fix, not "professional production."** When takes come back muddy, distant, or smeared, add the clause for the fault:

| Fault | Clause to add to Style |
|---|---|
| Muddy or blanketed | open defined low-mids, clear high-end air, crisp transients |
| Vocal sounds far away | close-mic lead vocal, intimate vocal presence |
| Loudness swings between sections | stable vocal intensity and loudness, consistent mix throughout |
| Instruments blur into one wall | layered instruments with clear separation |

All-purpose version: *"high-fidelity studio production, close-mic vocals, crisp transients, clear instrument separation, open low-mids, stable loudness."* Add mix words only for a real goal or a fault you've heard; otherwise they compete with the arrangement. *(Community field notes, adapted from [regiellis/suno-songwriter-agent-skill](https://github.com/regiellis/suno-songwriter-agent-skill))*

**Negatives don't belong here.** Mix notes like "no compression slam" in the palettes below are descriptions; in the actual Style field, say it positively ("dynamic, lightly compressed") and put anything that must not appear in Exclude.

## Palette: intimate bedroom folk

- **Instruments**: fingerpicked nylon-string or steel-string acoustic, soft brushed drums (or no drums), upright bass, occasional pedal steel
- **Vocal**: close-mic, breathy, slight rasp, mostly head voice, doubled in choruses
- **Mix**: room reverb, audible breath, dry vocal up front, no compression slam
- **Era markers**: any — this is timeless

## Palette: late-80s synthpop

- **Instruments**: DX7 bells, analog poly synth pads, gated reverb snare, programmed kick, slap or synth bass
- **Vocal**: clean and bright, big chorus harmonies, occasional vocoder doubling
- **Mix**: wide stereo, lots of reverb on drums and vocal, glossy
- **Era markers**: `[Late-80s Production]`, `[Gated Reverb]`, `[DX7 Bells]`

## Palette: late-90s trip-hop

- **Instruments**: dusty sampled drum loops, deep upright or sub bass, melancholy string samples, Rhodes, occasional turntable scratches
- **Vocal**: half-spoken female vocal, breathy, intimate, sometimes through telephone EQ
- **Mix**: lo-fi, vinyl crackle, slow tempo (80–95 bpm), wide reverb on snare
- **Era markers**: `[Late-90s Trip-Hop]`, `[Vinyl Crackle]`

## Palette: modern lo-fi bedroom pop

- **Instruments**: muted electric guitar with chorus pedal, simple drum machine, warm synth pads, simple bass
- **Vocal**: reverb-drenched, often pitched up or down slightly, doubled, sometimes whispered
- **Mix**: lo-fi, tape saturation, hiss, soft compression
- **Era markers**: `[Modern Bedroom Pop]`, `[Tape Saturation]`, `[Lo-Fi]`

## Palette: cinematic ambient

- **Instruments**: bowed strings, piano with felt mute, atmospheric pads, field recordings, sub bass
- **Vocal**: often wordless or whispered, treated with long reverb, sometimes a children's choir
- **Mix**: very wide, very wet, slow attack on everything, no percussion or extremely sparse
- **Era markers**: `[Cinematic]`, `[Ambient Texture]`

## Palette: neo-soul / mid-90s R&B

- **Instruments**: Rhodes electric piano, smooth bass (often slap-funky in chorus), live drums with tight kit, occasional muted trumpet, layered backing vocals
- **Vocal**: smooth, controlled, with occasional runs and adlibs, often layered in thirds and fifths
- **Mix**: warm, slightly compressed, vocal up front, swung 16th-note hi-hats
- **Era markers**: `[Mid-90s R&B]`, `[Neo-Soul]`

## Palette: trap-pop

- **Instruments**: 808 sub bass, trap hi-hats with rolls, sparse synth lead, atmospheric pads
- **Vocal**: melodic, often auto-tuned, half-sung half-rapped, layered with adlibs
- **Mix**: heavy sub low end, sparse arrangement, vocal sits forward
- **Era markers**: `[Late-2010s Trap-Pop]`, `[Trap Drums]`, `[808 Bass]`

## Palette: indie rock anthem

- **Instruments**: electric guitar with crunch tone, live drums, walking bass, occasional piano or synth pad in chorus
- **Vocal**: half-shouted in choruses, conversational in verses, sometimes male/female trade-offs
- **Mix**: live-band feel, drums hit hard, guitars wide, vocal slightly compressed
- **Era markers**: any 2000s onward

## Palette: synthwave

- **Instruments**: arpeggiated analog synth lead, gated reverb drum machine, synth bass, lush pads
- **Vocal**: often male, slight reverb, melodic, sometimes processed with chorus
- **Mix**: wide stereo, big reverb, mid-80s aesthetic
- **Era markers**: `[Synthwave]`, `[Late-80s Production]`

## Palette: gospel-soul

- **Instruments**: Hammond B3 organ, piano, walking bass, live drums, full choir, occasional brass section
- **Vocal**: powerful, belted, lots of runs, call-and-response with choir
- **Mix**: big room reverb, choir wide, lead vocal up front, dynamic
- **Era markers**: `[Gospel]`, `[Soul]`

## Palette: ambient devotional / sound healing

- **Instruments**: crystal singing bowls, Tibetan singing bowls, tingsha bells, Koshi chimes, drone (tanpura or synth pad), gentle hand drum or no percussion
- **Vocal**: wordless humming, mantra-style repetition, breathy, often layered in unison
- **Mix**: very long reverb tails, no compression, room-tone, slow swelling dynamics
- **Era markers**: `[Ambient]`, `[Atmospheric Pad]`, `[Reverent]`

## Building a custom palette

If none of the above fits, build one from scratch by answering:

1. **Tempo and feel** — bpm range, straight or swung, half-time feel?
2. **Drums** — live or programmed? Tight or roomy? Sparse or busy?
3. **Bass** — sub, upright, electric, synth?
4. **Harmonic instruments** — guitar (which kind), piano, synth, organ?
5. **Vocal identity** — gender, texture, register, processing
6. **Mix character** — wet/dry, lo-fi/hi-fi, wide/narrow, compressed or dynamic
7. **Era marker** — what period or production tradition does this echo?

Write that out as a Style brief using the template above, and use a few of the words as section cues.
