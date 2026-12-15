# Evals

Lightweight checks for the suno-songwriting skill.

- `prompts.md`: ten prompts with expected behavior, covering the default workflow, modes, fusion, instrumentals, duets, and the iterate step.
- `fixtures/good.md` should lint clean: `python3 suno-songwriting/scripts/lint_song.py evals/fixtures/good.md`
- `fixtures/bad.md` should fail with errors and many warnings.

These are not part of the installed skill.
