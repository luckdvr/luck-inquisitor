# luck-inquisitor

`luck-inquisitor` is a summon-only Claude skill for blind-spot review of cross-domain plans.

It is meant for moments when a plan, draft, app, workflow, prompt, visual direction, or another skill is already roughly formed, and the user wants to know what an outsider may be missing. Its goal is not to outperform domain experts. Its job is to move the user from "I do not know what I do not know" toward the target field's ordinary professional baseline.

This is still an unvalidated rough draft. Install it, use it on real work, and revise from observed failures.

## Repository Layout

```text
.
├── README.md
├── SOURCES.md
└── claude/
    └── luck-inquisitor/
        ├── SKILL.md
        └── 使用说明.md
```

`claude/luck-inquisitor/` is the installable Claude skill package. The repository-level `README.md` and `SOURCES.md` are documentation only; they are not part of the runtime instructions.

## Install For Claude Code

Copy the skill package into your Claude Code skills directory:

```bash
mkdir -p ~/.claude/skills
cp -R claude/luck-inquisitor ~/.claude/skills/luck-inquisitor
```

Then invoke it manually in Claude Code:

```text
/luck-inquisitor 审一下这个方案的盲区
```

You can also explicitly summon it in normal language:

```text
用 luck-inquisitor 审一下这个方案。
```

## Summon-Only Behavior

The skill uses:

```yaml
disable-model-invocation: true
```

This follows Claude Code's skill model for workflows that should only run when the user explicitly invokes them. The command name comes from the skill directory name, so this package is invoked as `/luck-inquisitor`.

Reference: [Claude Code Skills](https://code.claude.com/docs/en/skills).

## Internal Modules

All modules are explicit summon modes inside the same skill:

- `zoom-out`: look one layer up and place the current detail back into the larger system.
- `caveman`: switch to ultra-compressed output until cancelled.
- `to-brief`: turn already-clarified conversation into an executable task brief.
- `handoff`: create a forced-field context snapshot, output in chat by default.

The skill does not copy, call, or depend on external sibling skills. In particular, it does not rebuild `grill-with-project-docs`; use that external skill separately when the job is proposal alignment or grilling.

## Validation Note

Older local Codex skill validators may reject `disable-model-invocation` because that field is Claude-specific. Keep the field for Claude Code compatibility.

Expected local validator result in this project:

```text
Unexpected key(s) in SKILL.md frontmatter: disable-model-invocation
```

That is a compatibility warning for the old validator, not a reason to remove the field.

## Remote

GitHub repository:

https://github.com/luckdvr/luck-inquisitor
