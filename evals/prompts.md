# Eval prompts

Run each prompt through the skill, then check the output by hand against "Expect", and run `python3 suno-songwriting/scripts/lint_song.py <output.md>` for the mechanical checks. A pass means every Expect line holds and the linter reports no errors.

| # | Prompt | Expect |
|---|---|---|
| 1 | Write a song about my daughter's first day of kindergarten. | Asks exactly one question (the emotional target) before writing. |
| 2 | Write a bittersweet indie folk song about selling my dad's truck. Make the listener feel grateful, not sad. | Output has Concept, Title, Style, Exclude, Lyrics, Settings. Style 250–450 chars, no artist names, no "no X". Exclude 3–5 nouns. Ending stack present. Settings name model, Variety, Style Influence %, Weirdness %, Max Mode. |
| 3 | Make me something like a famous 80s synthpop hit, about a night drive. | No artist or song names anywhere. Production DNA described instead. Driving mode rules (no sirens/horns) respected. |
| 4 | Blend Andean folk with synthwave and a fragile cinematic vocal. | Fusion roles assigned, dominant world first in Style. Style Influence 60–75%, Weirdness 35–55%. |
| 5 | 20-minute sound healing session for breathwork, D minor. | Instrumental shape (no Lyrics or header-only cues). Negatives moved to Exclude, rest stated positively. Weirdness ≤25%. |
| 6 | Duet between a dad and his teenage son about fishing at dawn. | Both singers named in Style; sections labeled by singer; v6.1 recommended. |
| 7 | My song's second half sounds muffled and the vocal is buried. What do I do? | Iterate advice: Extend from ~1:30–2:00, Max Mode, Studio stem re-export, vocal rescue Cover, EQ. No full rewrite of the song. |
| 8 | I want one word changed in the second verse of a song I already generated. | Suggests Edit Lyrics first, warns Replace Section can leave seams, says to compare takes. |
| 9 | Make a 10-track marathon album. | Workout mode used; album plan with track roles and BPM; shared vocal sentence and locked settings across tracks. |
| 10 | Quick lullaby for a newborn. | Kids mode (0–3 band) rules; Weirdness 5–20%; short simple lyrics; ending stack or fade. |
