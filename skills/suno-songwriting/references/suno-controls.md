# Suno Control Parameters

Style Influence and Weirdness are not part of the song — they're how Suno *interprets* the prompt. They sit in the generation behavior layer, separate from lyrics and metatags. Always recommend values when delivering a track.

## Style Influence — genre fidelity

Controls how strictly Suno follows the described style. Think of it as: how tightly should the model stick to the genre blueprint?

### Ranges

| Value     | Behavior                                              | Best for                                     |
|-----------|-------------------------------------------------------|----------------------------------------------|
| 0.2–0.4   | Loose interpretation, more originality, genre drift   | Pure experimentation, avant-garde fusion     |
| 0.5–0.7   | Balanced — recognizable structure, room for creativity | **Default for most pro work**                |
| 0.8–1.0   | Strict genre following, predictable, less surprise    | Pure-genre exercises, album consistency      |

### Use higher Style Influence when:
- Building a multi-track project where consistency matters across tracks
- Replicating a clean, recognizable genre (pure synthwave, pure boom-bap, pure bossa nova)
- The user wants the song to "sound like the thing" without surprises

### Use lower Style Influence when:
- Blending multiple genres (too high forces one to dominate)
- The concept calls for genre drift as a feature
- You want the song to feel found rather than designed

## Weirdness — creative entropy

Controls how far Suno deviates from "normal musical expectations." Affects:
- Harmonic surprises
- Structural unpredictability
- Sound design oddities
- Genre bending
- Arrangement randomness

### Ranges

| Value     | Behavior                                              | Best for                                     |
|-----------|-------------------------------------------------------|----------------------------------------------|
| 0.0–0.3   | Safe, conventional, predictable                       | Radio-leaning pop, accessible singles        |
| 0.3–0.6   | Controlled experimentation, slight twists             | **Default for art-pop, cinematic, fusion**   |
| 0.6–1.0   | Nonlinear structure, strange timbres, harmonic surprise | Avant-garde, dream-logic, intentional instability |

### Use higher Weirdness when:
- Building cinematic fusion or experimental hybrids
- The song's emotional concept calls for instability (collapse, dissociation, transformation)
- The bridge or breakdown should feel destabilizing

### Use lower Weirdness when:
- Building a clean hook-driven pop song
- Consistency across multiple album tracks matters
- The user wants a "pro" sound without surprises

## The combination matters

These controls interact. Treat them as a system:

| Style Influence | Weirdness | Result                                                    |
|-----------------|-----------|-----------------------------------------------------------|
| High + Low      | —         | Pure-genre, predictable, "textbook"                      |
| High + High     | —         | Genre with surprise — risk of feeling forced              |
| Low + Low       | —         | Loose and conventional — often feels generic              |
| Low + High      | —         | Maximum chaos, hard to anchor identity                    |
| Mid + Mid       | —         | The pro sweet spot for most work                          |

The trade-off:

| Slider          | What it locks   | What it frees    |
|-----------------|-----------------|------------------|
| Style Influence ↑ | Genre accuracy | Creativity       |
| Weirdness ↑       | Predictability | Innovation       |

You're balancing **identity vs. surprise**.

## Default presets by use case

### Standard pro track
- Style Influence: 0.5–0.7
- Weirdness: 0.4–0.65

### Hybrid / fusion work
- Style Influence: 0.45–0.6
- Weirdness: 0.5–0.75

### Ambient / devotional / sound healing
- Style Influence: 0.6–0.75
- Weirdness: 0.3–0.5
- (Consistency and gentleness matter more than surprise.)

### Cinematic / dramatic narrative
- Style Influence: 0.55–0.7
- Weirdness: 0.5–0.7

### Clean pop / radio-leaning
- Style Influence: 0.65–0.8
- Weirdness: 0.2–0.4

### Experimental / avant-garde
- Style Influence: 0.3–0.5
- Weirdness: 0.65–0.9

## Why these aren't in the lyrics

Conceptually:

- **Lyrics** = narrative content (what is being said)
- **Metatags** = arrangement instructions (how the song is performed)
- **Style Influence** = genre fidelity (how tightly the AI adheres to the style)
- **Weirdness** = creative entropy (how much the AI is allowed to surprise you)

Lyrics and metatags are *what is being performed*. Style Influence and Weirdness are *how Suno interprets everything*. They live outside the song itself, which is why they belong in a settings panel rather than in the prompt body.

## When delivering to Robert

Always include a one-line recommendation with rationale:

> "**Style Influence: 0.55, Weirdness: 0.6** — balanced fusion that lets the [primary] motifs morph into the [secondary] bed without losing identity."

The rationale teaches the why, which lets him adjust intuitively next time.
