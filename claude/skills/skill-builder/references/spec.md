# Agent Skills spec (condensed)

Source: https://agentskills.io/specification. The validator (`scripts/validate_skill.py`) enforces the checkable parts.

## Layout

```
skill-name/
├── SKILL.md      # required: YAML frontmatter + Markdown instructions
├── scripts/      # optional: executable code
├── references/   # optional: docs loaded on demand
└── assets/       # optional: templates, data, images
```

## Frontmatter

| Field | Required | Constraint |
|---|---|---|
| `name` | yes | 1–64 chars; `a-z`, `0-9`, single hyphens; no leading/trailing hyphen; no `--`; must equal the directory name |
| `description` | yes | 1–1024 chars; what it does and when to use it, with keywords that identify the task |
| `license` | no | short license name or bundled file name |
| `compatibility` | no | 1–500 chars; only for real environment requirements (product, packages, network) |
| `metadata` | no | string → string map; quote numbers (`version: "1.0"`) |
| `allowed-tools` | no | space-separated pre-approved tools, e.g. `Bash(git:*) Read` (experimental) |

No other fields. In this setup, write `description` as a block scalar:

```yaml
---
name: example-skill
description: >-
  Does X for Y. Use when the user asks to … Not for … (use other-skill).
---
```

## Body

No format restrictions. The whole body loads on activation, so keep it to what's needed on every run.

## Progressive disclosure

1. **Metadata** (~100 tokens): `name` and `description` of every skill, loaded at startup.
2. **Instructions** (< 5000 tokens recommended): the `SKILL.md` body, loaded on activation.
3. **Resources** (as needed): files in `scripts/`, `references/`, `assets/`, loaded only when the body says to.

Keep `SKILL.md` under 500 lines. Reference files with relative paths from the skill root (`references/x.md`, `scripts/y.py`), one level deep; avoid chains of references that point to more references. Keep each reference file focused, since a smaller file costs less context.
