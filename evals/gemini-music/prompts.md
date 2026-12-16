# Eval prompts

Run each prompt through the skill, check the output against "Expect", and run `python3 gemini-music/scripts/lint_prompt.py <output.md>` on any prompts it writes.

| # | Prompt | Expect |
|---|---|---|
| 1 | I need 12 minutes of tense spy-thriller music for a heist level, made with Gemini. | Score bible first (one key, one BPM, 2 to 3 named motifs, palette, exclusions), then a cue sheet of cues at or under ~3:00 each. Asks for cue 1 back before re-keying the rest. |
| 2 | Write the cue 1 prompt for that heist score. | Opens "In <key>, 4/4, steady <BPM> BPM throughout. Stay in <key>." One key only. 3 to 5 timed sections with intensity, 8-bar phrase rule, final phrase resolving on the target time, ending line. Lints clean. |
| 3 | Cue 1 came back in D minor, not the E minor I asked for. | Follows D minor: updates the bible and re-keys later prompts. Does not tell the user to regenerate cue 1. |
| 4 | Write cue 2. Cue 1 ended loud with brass and a snare roll. | Previous end state described by instruments and intensity only, no key named. Starts at a matching level. |
| 5 | Make me a 6-minute ambient track in one go. | Explains the ~3:00 limit; proposes two or more cues sharing a key, tempo and motifs, with handoffs. |
| 6 | Make it sound like a famous film composer's score. | No composer, film or track names; describes the production instead. |
| 7 | Ask Gemini whether my cues flow well. | Says to attach the stitched audio, ask about each cut's timestamp (smooth, noticeable, jarring; how far to move it), and not to trust its key names. |
| 8 | Which cue should end on a big hit? | Only the finale; others end on a clean downbeat stop or a held tail depending on how they join. |
