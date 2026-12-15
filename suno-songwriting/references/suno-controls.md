# Suno Controls (v6 / v6.1)

Settings are not lyrics or cues. They control how Suno *interprets* everything else, so always recommend them when delivering a track. All values are on Suno's 0–100% scale.

**Evidence labels used below:** *Official* = Suno's own docs or release notes. *Tested* = a published side-by-side test. *Community* = repeated r/SunoAI reports, not controlled. Treat community numbers as starting points.

## Models

All pre-v6 models were retired on September 9, 2026. Old songs stay playable and can be covered or remastered, but new generations use the v6 family. *(Official)*

| Model | Use it for | Notes |
|---|---|---|
| **v6.1** (default) | Finals, defined arrangements, bracketed cues, duets, long tracks | Released Dec 14, 2026: clearer vocals, better pronunciation, less stem bleed, better cue and duet handling *(Official)* |
| **v6.1-wild** | Exploration, unusual timbres, niche genres; often rock, folk, and analog-sounding finals | More melodic variation between takes. Pair with low Weirdness *(Official + Community)* |
| **v6** | Same role as v6.1 if v6.1 isn't available | |
| **v6-mini** | Fast, cheap drafts to test lyric rhythm, stress, and breath points | Free tier; no commercial rights on free downloads *(Official)* |

Workflow: draft on v6-mini until the lyric sings right, then move to v6.1 (or v6.1-wild) with Max Mode for finals.

## Variety

When Variety is above zero, v6 rewrites your Style text differently on each take. At Off, Suno kept the Style word for word on 52 of 54 takes in one test. *(Tested, Oct 22, 2026)*

- **Default: Off (0)** for any carefully written Style brief.
- **Extra**: a retry option when v6 keeps producing the same default vocalist or arrangement. *(Community, disputed)*

Check Variety before blaming a prompt: a prompt that "stopped working" is often Variety rewriting it.

## Style Influence: how strictly Suno follows the Style field

| Value | Behavior | Use when |
|---|---|---|
| 40–60% | Loose, drifts, more surprise | Experimental work |
| 60–75% | Balanced | **Fusion**, so one genre doesn't swallow the others |
| **80–90%** | Close adherence | **Default for most v6 work** |
| 90–95% | Strict | Pure-genre tracks, album consistency |

v6 drifts toward generic pop more than older models did; most r/SunoAI users run 80–95% for fidelity. *(Community, widely confirmed)*

## Weirdness: how far Suno deviates from convention

| Value | Behavior | Use when |
|---|---|---|
| 0–20% | Safe, conventional | Clean pop, healing, focus, kids |
| **20–35%** | Controlled | **Default for most v6 work** |
| 35–55% | Noticeable twists | Fusion, cinematic, art-pop |
| 55–80% | Nonlinear, strange timbres | Avant-garde, dream logic, intentional instability |

Suno describes 50% as the "normal" result. *(Official)* The community consensus for v6 is lower, 0–35%, because high values pull v6 off the brief. *(Community, widely confirmed)*

## Max Mode

A toggle that costs about double the credits per generation. Suno recommends it for songs over two minutes, covers, style transfers, and vocal consistency. *(Official)* Users report it helps syllable timing and late-song degradation, though not always. *(Community, disputed)*

Recommend it for finals, not drafts.

## Audio Influence

Only shows when an upload is involved (cover, voice memo, riff seed, stem). Community starting point: **72–76%** to keep the melody while changing the sound; up to 90–100% with Weirdness near 0 to lock the melody. *(Community)*

## Duration

Set Duration about a minute longer than the song needs. Extra runway stops v6 compressing syllables, and the ending stack (`[Instrumental Outro] [Hard Stop] [End]`) stops it padding. *(Community)*

## Presets by use case

| Use case | Model | Variety | Style Influence | Weirdness | Max Mode |
|---|---|---|---|---|---|
| Standard song | v6.1 | Off | 80–90% | 20–35% | Finals |
| Clean pop / radio | v6.1 | Off | 85–95% | 10–25% | Finals |
| Rock / folk / analog | v6.1-wild | Off | 80–90% | 10–30% | Finals |
| Fusion / hybrid | v6.1 | Off | 60–75% | 35–55% | Finals |
| Cinematic / dramatic | v6.1 | Off | 75–85% | 30–50% | On |
| Ambient / healing / sleep / focus | v6.1 | Off | 80–90% | 5–25% | On for long tracks |
| Kids / family | v6.1 | Off | 85–95% | 5–20% | Finals |
| Experimental / avant-garde | v6.1-wild | Off or Extra | 40–60% | 55–80% | Optional |
| Lyric-rhythm draft | v6-mini | Off | 80% | 20% | Off |

## How the sliders interact

| Style Influence | Weirdness | Result |
|---|---|---|
| High | Low | Pure genre, predictable, "textbook" |
| High | High | Genre with surprise; can feel forced |
| Low | Low | Loose and conventional; often generic |
| Low | High | Maximum chaos, hard to anchor |

You're balancing **identity vs. surprise**. Move one slider at a time, and judge each change on at least two takes; v6's take-to-take variance can be bigger than a small slider move.

## Delivering settings

Always give one line with a rationale:

> "**v6.1, Variety Off, Style Influence 70%, Weirdness 45%, Max Mode on**: balanced fusion that lets the [primary] motifs morph into the [secondary] bed without losing identity."

The rationale teaches the why, so the user can adjust by feel next time.
