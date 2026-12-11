# Guide for agents

## Repository purpose

This repository is a portable agent skill for editing AI-sounding prose. `SKILL.md` is the source of truth.

## Structure

- `SKILL.md`: agent prompt and editing rules
- `README.md`: installation and usage documentation
- `CHANGELOG.md`: release notes
- `.claude-plugin/`: Claude plugin manifests
- `.cursor-plugin/`: Cursor plugin manifest
- `agents/openai.yaml`: OpenAI-compatible agent metadata
- `package.json`: pi package metadata
- `scripts/validate-package.py`: package and prompt validator

## Editing rules

- Keep `SKILL.md` and `README.md` in sync.
- Preserve the meaning and facts of source text.
- Keep YAML metadata valid.
- Update the version consistently in `SKILL.md`, plugin manifests, and `CHANGELOG.md`.
- Run `python3 scripts/validate-package.py` after changing package metadata or the skill.

## Writing style

Use short sentences, active voice, common words, and direct headings.
