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

### Claude.ai

Download [`suno-songwriting.skill`](suno-songwriting.skill) or zip the [`suno-songwriting/`](suno-songwriting/) folder, then upload it in Claude under Customize > Skills > Upload a skill.

## Package Layout

- [`suno-songwriting/`](suno-songwriting/) - canonical source
- [`skills/suno-songwriting/`](skills/suno-songwriting/) - standalone Agent Skills layout
- [`plugins/suno-songwriting/`](plugins/suno-songwriting/) - Claude Code plugin wrapper
- [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) - Claude Code marketplace manifest
- [`suno-songwriting.skill`](suno-songwriting.skill) - packaged skill bundle

## Discovery Keywords

Suno, Suno AI, songwriting, AI music, lyrics, lyric writing, song prompts, metatags, chorus, hook, bridge, verse, album construction, genre fusion, Agent Skills, Claude Skills, Claude Code plugin, Codex Skills.
