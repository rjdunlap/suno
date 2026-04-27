# Suno Songwriting Skill

A portable Agent Skill for writing structurally sound, performance-ready songs for Suno AI: lyrics, prompts, hooks, choruses, bridges, metatags, album arcs, specialty modes, and genre-fusion tracks.

## Browse the Skill

The canonical readable source lives in [`suno-songwriting/`](suno-songwriting/):

- [`suno-songwriting/SKILL.md`](suno-songwriting/SKILL.md) contains the main workflow and operating rules.
- [`suno-songwriting/references/`](suno-songwriting/references/) contains the detailed reference files for lyric craft, structure, genre fusion, Suno controls, specialty modes, and quality checks.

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

## Package Layout

- [`suno-songwriting/`](suno-songwriting/) - canonical source
- [`skills/suno-songwriting/`](skills/suno-songwriting/) - standalone Agent Skills layout
- [`plugins/suno-songwriting/`](plugins/suno-songwriting/) - Claude Code plugin wrapper
- [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) - Claude Code marketplace manifest
- [`gemini-extension.json`](gemini-extension.json) - Gemini CLI extension manifest
- [`suno-songwriting.skill`](suno-songwriting.skill) - packaged skill bundle

## Marketplace Discovery

For Gemini CLI gallery discovery, this repository includes a root [`gemini-extension.json`](gemini-extension.json). Add the GitHub topic `gemini-cli-extension` in the repository About panel so the Gemini extension gallery can index it.

For Claude Code discovery, this repository includes [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json), so users can add it as a plugin marketplace.

## Discovery Keywords

Suno, Suno AI, songwriting, AI music, lyrics, lyric writing, song prompts, metatags, chorus, hook, bridge, verse, album construction, genre fusion, Agent Skills, Claude Skills, Claude Code plugin, Codex Skills, Gemini CLI extension, Gemini Skills.
