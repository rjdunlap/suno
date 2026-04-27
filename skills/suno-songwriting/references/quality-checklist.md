# Pre-Generation Quality Checklist

Run through this before sending a Suno prompt to Robert. If any check fails, fix it before generation — fixing in the prompt is cheaper than re-rolling.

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
- [ ] Vocal tags repeated in every major section (anchoring against drift)
- [ ] Emotional shifts are intentional (soft → powerful, intimate → expansive)
- [ ] Pronunciation risks addressed (unfamiliar words reinforced through repetition)

## 5. Lyrics

- [ ] Lines are *performable*, not just readable
- [ ] No lines too long for clean singing
- [ ] Chorus has: repetition, simplicity, emotional clarity
- [ ] Each section does ONE job
- [ ] If environmental/FX sounds are wanted, they're written into the lyrics descriptively (not relying on `[FX]` tags alone)

## 6. Tag control

- [ ] 3–5 tags per section (not more)
- [ ] One dominant trait, others supporting
- [ ] No conflicting moods (`[Melancholy][Happy]`)
- [ ] Tags reinforce structure, don't fight it

## 7. Style fusion balance (if blending genres)

- [ ] Primary genre (anchor) identified
- [ ] Secondary influences assigned roles
- [ ] Hierarchy is reflected in tag count (more tags for dominant influence)
- [ ] Roughly 50/30/20 weighting, not equal

## 8. Suno control parameters

- [ ] Style Influence value chosen with rationale
- [ ] Weirdness value chosen with rationale
- [ ] Values appropriate to use case (see `suno-controls.md`)

## 9. Transitions

- [ ] Bridge has explicit transformation cue (not just `[Bridge]`)
- [ ] Section changes guided with cues like `[Build]`, `[Breakdown]`, `[Atmospheric Transition]`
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
- Tag control ___
- Emotional arc ___
- Style balance ___

**Total: ___ / 30**

Aim for 22+ before generating. Below 22, fix the weakest dimension first.

## The underlying principle

Great Suno tracks are not creative explosions. They are **controlled systems with intentional unpredictability**. The checklist exists to confirm the *control* part. Suno will provide the unpredictability on its own.
