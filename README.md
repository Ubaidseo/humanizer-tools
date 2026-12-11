# Humanizer Tools

A portable agent skill for finding and removing common AI-writing patterns while preserving the writer's claims and meaning.

## Installation

### Claude Code

```text
/plugin marketplace add Ubaidseo/humanizer-tools
/plugin install humanizer-tools@humanizer-tools
```

### Codex

```bash
npx skills add Ubaidseo/humanizer-tools --global --agent codex
```

### pi

```bash
pi install git:github.com/Ubaidseo/humanizer-tools
```

### Other agents

Copy `SKILL.md` into the skill directory used by the agent.

## Usage

Call the skill directly:

```text
/humanizer-tools

[paste text]
```

Or ask it to edit a specific file:

```text
Humanize the prose in docs/launch-post.md
```

## What it checks

- Direct claims instead of staged contrasts
- Repeated closers and dramatic fragments
- Rule-based rhythm and forced triads
- Inflated claims and vague attribution
- Decorative headings, bold labels, and chat residue
- Missing subjects and unnecessary qualifiers
- Repeated content aimed at the wrong reader

Humanizer Tools preserves facts, names, numbers, quotes, citations, and source relationships. It does not try to evade AI detectors.

## Repository layout

- `SKILL.md` contains the portable agent prompt.
- `.claude-plugin/` contains Claude plugin metadata.
- `.cursor-plugin/` contains Cursor plugin metadata.
- `agents/openai.yaml` contains OpenAI-compatible agent metadata.
- `package.json` exposes the repository as a pi package.
- `scripts/validate-package.py` checks package metadata and skill structure.

## License

MIT
