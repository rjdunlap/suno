# Gemini music evals

Lightweight checks for the gemini-music skill.

- `prompts.md`: eval prompts with expected behavior.
- `fixtures/good.md` should lint clean: `python3 gemini-music/scripts/lint_prompt.py evals/gemini-music/fixtures/good.md`
- `fixtures/bad.md` should fail (two keys, no key-first opening, over 3:00, a reference work, no ending).

These are not part of the installed skill.
