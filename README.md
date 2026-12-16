# Suno Songwriting Skill

A portable Agent Skill for writing structurally sound, performance-ready songs for **Suno v6 / v6.1**: lyrics, Style and Exclude prompts, hooks, choruses, bridges, section cues, settings, album arcs, specialty modes, and genre-fusion tracks.

Version 6.0.0 targets Suno v6.1 (December 2026). See [`CHANGELOG.md`](CHANGELOG.md).

This repo also carries a second skill, [`gemini-music/`](gemini-music/), for writing **Gemini (Lyria)** music prompts: instrumental cues and multi-cue scores (game levels, scenes) that share one key, one tempo and named motifs. See [Gemini Music Skill](#gemini-music-skill) below.

## Browse the Skill

The canonical readable source lives in [`suno-songwriting/`](suno-songwriting/):

- [`suno-songwriting/SKILL.md`](suno-songwriting/SKILL.md) contains the main workflow and operating rules.
- [`suno-songwriting/references/`](suno-songwriting/references/) contains the detailed reference files for lyric craft, structure, genre fusion, Suno controls, specialty modes, and quality checks.
- [`suno-songwriting/references/user-profile.md`](suno-songwriting/references/user-profile.md) is an optional profile you can fill in so the skill knows your name, background, and preferences.
- [`suno-songwriting/scripts/lint_song.py`](suno-songwriting/scripts/lint_song.py) checks a delivered song's field lengths, cues, and common v6 mistakes.

The same skill is also mirrored at [`skills/suno-songwriting/`](skills/suno-songwriting/) for generic Agent Skills installers and indexes.

## Install

### Claude Code

Add this repo as a Claude Code plugin marketplace, then install the skill plugin:

```text
/plugin marketplace add rjdunlap/suno
/plugin install suno-songwriting@suno
```

### Codex / Agent Skills Installers

Install the standalone skill folder from GitHub:

```text
npx codex-marketplace add rjdunlap/suno/skills/suno-songwriting --skill
```

### Gemini CLI

Install as a Gemini CLI extension:

```text
gemini extensions install https://github.com/rjdunlap/suno
```

Or install just the standalone Agent Skill:

```text
gemini skills install https://github.com/rjdunlap/suno.git --path skills/suno-songwriting
```

### Claude.ai

Download [`suno-songwriting.skill`](suno-songwriting.skill) or zip the [`suno-songwriting/`](suno-songwriting/) folder, then upload it in Claude under Customize > Skills > Upload a skill.

## What the skill outputs

Each song comes back as separate fields you paste into Suno's Custom mode: **Title**, **Style**, **Exclude**, **Lyrics**, and **Settings** (model, Variety, Style Influence, Weirdness, Max Mode, Duration).

## Package Layout

- [`suno-songwriting/`](suno-songwriting/) - canonical source
- [`skills/suno-songwriting/`](skills/suno-songwriting/) - standalone Agent Skills layout
- [`plugins/suno-songwriting/`](plugins/suno-songwriting/) - Claude Code plugin wrapper
- [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) - Claude Code marketplace manifest
- [`gemini-extension.json`](gemini-extension.json) - Gemini CLI extension manifest
- [`suno-songwriting.skill`](suno-songwriting.skill) - packaged skill bundle
- [`gemini-music/`](gemini-music/), [`skills/gemini-music/`](skills/gemini-music/), [`plugins/gemini-music/`](plugins/gemini-music/), [`gemini-music.skill`](gemini-music.skill) - the Gemini music skill, same layout
- [`evals/`](evals/) - eval prompts and lint fixtures (not installed); [`evals/gemini-music/`](evals/gemini-music/) for the Gemini skill
- [`scripts/sync.py`](scripts/sync.py) - copies each canonical skill folder to its mirrors and rebuilds its bundle

## Editing

Edit only the canonical folders (`suno-songwriting/`, `gemini-music/`), then run:

```text
python3 scripts/sync.py
```

CI runs `python3 scripts/sync.py --check` and fails if a mirror or the bundle is out of date.

## Gemini Music Skill

[`gemini-music/SKILL.md`](gemini-music/SKILL.md) covers what Gemini's music tool can and can't do (about 3 minutes per track; tempo holds, key drifts; it can't review audio it wasn't given), the score bible, key-first prompts that name only one key, timed sections with intensity, 8-bar phrases that resolve on a target time, choosing hard-stop vs held-tail endings, and passing each cue's end state into the next.

- [`gemini-music/references/`](gemini-music/references/): a blank score bible template, stitching steps, and a worked example from a game's 15-minute match score.
- [`gemini-music/scripts/lint_prompt.py`](gemini-music/scripts/lint_prompt.py) checks prompts (one key, key first, timed sections on bar lines, ending, length).
- [`gemini-music/scripts/analyze_cue.py`](gemini-music/scripts/analyze_cue.py) measures what came back: length, tempo, key and ending (`pip install librosa`).

Install it the same ways as the Suno skill, swapping the name:

```text
/plugin install gemini-music@suno
npx codex-marketplace add rjdunlap/suno/skills/gemini-music --skill
gemini skills install https://github.com/rjdunlap/suno.git --path skills/gemini-music
```

For Claude.ai, upload [`gemini-music.skill`](gemini-music.skill).

## Marketplace Discovery

For Gemini CLI gallery discovery, this repository includes a root [`gemini-extension.json`](gemini-extension.json). Add the GitHub topic `gemini-cli-extension` in the repository About panel so the Gemini extension gallery can index it.

For Claude Code discovery, this repository includes [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json), so users can add it as a plugin marketplace.

## Discovery Keywords

Suno, Suno AI, Suno v6, Suno v6.1, Gemini music, Lyria, game music, soundtrack, score bible, songwriting, AI music, lyrics, lyric writing, song prompts, metatags, chorus, hook, bridge, verse, album construction, genre fusion, Agent Skills, Claude Skills, Claude Code plugin, Codex Skills, Gemini CLI extension, Gemini Skills.
