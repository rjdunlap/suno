# Changelog

## gemini-music 1.0.0 (2026-12-16)

New skill for Gemini (Lyria) music prompts, from the lessons of scoring a game's map music with Gemini.

### Added
- `gemini-music/SKILL.md`: Gemini's limits (~3:00 per track, tempo holds, key drifts, no audio review without the file), score bible, key-first prompt anatomy naming one key only, timed sections with intensity and "no climax" markers, 8-bar phrases that resolve on a target time, ending choice (downbeat stop, held tail, final hit), cue-to-cue handoffs, and how to get a real listening review.
- `references/score-bible-template.md`, `references/stitching.md`, and `references/example-game-score.md` (a six-cue, 15-minute match score with what went wrong).
- `scripts/lint_prompt.py` and `scripts/analyze_cue.py`, with eval prompts and fixtures under `evals/gemini-music/`.
- `scripts/sync.py` now syncs every skill in `SKILLS`; CI lints the Gemini fixtures. The Claude Code marketplace lists `gemini-music`.

## 6.0.0 (2026-12-15)

Retargets the skill at Suno v6.1 and the v6 family. Pre-v6 models were retired on September 9, 2026.

### Changed
- **Output contract.** Songs are delivered as separate Title, Style, Exclude, Lyrics, and Settings fields instead of one combined prompt. Instrumentals get their own shape.
- **Field limits.** Replaced the "~1,500 character prompt" rule with Suno's real limits: Style 1,000, Exclude 1,000, Lyrics 5,000.
- **Style field.** Written as a producer brief (identity, pulse, players, performance, arc, mix, constraints), 250–450 characters, with a default vocal-forward mix line.
- **Section cues.** One short cue per section, three descriptors at most, no per-line tags. Dynamics are described in the Style brief, where v6 follows them more reliably.
- **Settings.** Sliders on Suno's 0–100% scale with v6 community defaults (Style Influence 80–90%, Weirdness 20–35%), plus model choice, Variety, Max Mode, Duration, and Audio Influence.
- **Negatives** move from Style to Exclude, as short nouns. Mode-file examples get a conversion rule.
- **Vocal identity** is anchored in the Style brief instead of being re-tagged on every section.
- **Generic user.** Removed hard-coded personal details; added an optional `references/user-profile.md`.

### Added
- Default ending stack: `[Instrumental Outro] [Hard Stop] [End]`.
- Iterate step: listen to both takes, Extend first, vocal rescue, Edit Lyrics, and when Replace Section is risky.
- v6 failure-mode playbook in `gotchas.md` (second-half degradation, muffled vocals, genre drift, broken edits, remastering).
- v6 lyric formatting (stretched vowels, breath commas, caps for stress, parentheses for backing vocals), hook rules, and an AI-cliché ban list in `lyric-craft.md`.
- Duet guidance, evidence labels on tags, and Voices / Custom Models guidance for albums.
- Optional handoff to the Suno MCP when it's connected.
- Instrument-activity verbs, vocal register/texture descriptions, and a fault-to-production-clause table in `style-dna.md` (adapted from regiellis/suno-songwriter-agent-skill).
- Intro guidance, one-lever-per-run iteration, Extend tips, and a recipe log for keepers.
- Translation and multilingual rules in `lyric-craft.md`.
- `scripts/lint_song.py`: checks field lengths, cue size, per-line tags, inline negatives, clichés, and the ending stack.
- `evals/`: ten eval prompts and lint fixtures.
- `scripts/sync.py` and a CI check that keeps the three mirrors and the `.skill` bundle identical to `suno-songwriting/`.

### Fixed
- The `.skill` bundle stored Windows backslash paths; it's now rebuilt with forward slashes.

## 1.0.0 (2026-04-27)

Initial release.
