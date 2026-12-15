# Pre-Generation Quality Checklist

Run through this before delivering a Suno song. If any check fails, fix it before generation — fixing in the prompt is cheaper than re-rolling.

## 1. Concept

- [ ] Single emotional core identified (longing, transformation, awe, etc.)
- [ ] Song describable in one sentence
- [ ] Clear emotional shift from beginning to end (not a static mood)

If the concept is fuzzy, the track will feel unfocused regardless of how clean the production is.

## 2. Structure

- [ ] Clear arc — sections in deliberate order
- [ ] Each section has a distinct role:
  - Verse = story
  - Pre-chorus = tension
  - Chorus = emotional peak
  - Bridge = contrast
- [ ] Energy increases or transforms over time
- [ ] There is a final payoff moment (climax, final chorus, or resolution)

## 3. Energy flow

- [ ] Verse energy lower than chorus
- [ ] Pre-chorus actually builds tension
- [ ] Chorus is the highest energy point until the final chorus
- [ ] Final chorus is biggest moment
- [ ] No two adjacent sections at the same energy level

## 4. Vocal design

- [ ] Vocal identity is consistent (same gender/style descriptors throughout)
- [ ] Vocal identity written into the Style brief, and echoed in each major section's cue (not every line)
- [ ] Emotional shifts are intentional (soft → powerful, intimate → expansive)
- [ ] Pronunciation risks addressed (unfamiliar words reinforced through repetition)

## 5. Lyrics

- [ ] Lines are *performable*, not just readable
- [ ] No lines too long for clean singing
- [ ] Chorus has: repetition, simplicity, emotional clarity
- [ ] Each section does ONE job
- [ ] If environmental/FX sounds are wanted, they're written into the lyrics descriptively (not relying on `[FX]` tags alone)
- [ ] Hook is the title, 3–8 syllables, heard early, repeated
- [ ] At most one word from the AI-cliché ban list (`lyric-craft.md`)
- [ ] Held notes, breaths, and stresses formatted for v6 (stretched vowels, mid-line commas, caps)

## 6. Fields and cues

- [ ] Style is a producer brief: identity first, instrument jobs, vocal sentence, Arc sentence, one mix line
- [ ] Style is 250–450 characters (1,000 max), with no artist names and no negatives
- [ ] Exclude is 3–5 short nouns
- [ ] One cue per section, three descriptors at most, no per-line tags
- [ ] No conflicting moods (`[Melancholy][Happy]`)
- [ ] Ending stack after the last lyric
- [ ] Lyrics under 5,000 characters

## 7. Style fusion balance (if blending genres)

- [ ] Primary genre (anchor) identified
- [ ] Secondary influences assigned roles
- [ ] Hierarchy is reflected in the Style brief (dominant influence first, with the most instrument detail)
- [ ] Roughly 50/30/20 weighting, not equal

## 8. Suno control parameters

- [ ] Model chosen (v6.1, v6.1-wild, or v6-mini for drafts)
- [ ] Variety set (Off unless there's a reason)
- [ ] Style Influence and Weirdness chosen with rationale (0–100% scale)
- [ ] Max Mode and Duration recommended
- [ ] Values appropriate to use case (see `suno-controls.md`)

## 9. Transitions

- [ ] Bridge has explicit transformation cue (not just `[Bridge]`)
- [ ] Section changes guided with short cues and described in the Style Arc sentence
- [ ] Bridge changes something meaningful (emotion, rhythm, texture, or harmony)

## 10. Emotional progression

Walk through it:

- What does Verse 1 feel like?
- What changes by the Chorus?
- What is different by the final chorus?

If the answer to any of these is "nothing," the song will feel static.

## 11. Memorability

- [ ] Clear hook (chorus has a definable identity)
- [ ] Repetition in key moments
- [ ] Could someone hum the chorus after one listen?

## 12. The strip-test

> If you removed everything except the chorus, would you still recognize the song?

- Yes → strong identity, ship it
- No → rebuild the hook before generating

## Optional scoring system

Rate each section out of 5:

- Concept clarity ___
- Structure strength ___
- Vocal consistency ___
- Fields and cues ___
- Emotional arc ___
- Style balance ___

**Total: ___ / 30**

Aim for 22+ before generating. Below 22, fix the weakest dimension first.

## The underlying principle

Great Suno tracks are not creative explosions. They are **controlled systems with intentional unpredictability**. The checklist exists to confirm the *control* part. Suno will provide the unpredictability on its own.
