# Sources And Adaptation Notes

This repository borrows ideas, not source text. Standalone packages live in `claude/luck-inquisitor/` and `codex/luck-inquisitor/`; this file records provenance so the skill body can stay lean.

## OpenAI Codex Skills And GPT-6 Guidance

Sources: [Build skills](https://learn.chatgpt.com/docs/build-skills), [GPT-6 prompting guidance](https://developers.openai.com/api/docs/guides/latest-model#prompting-best-practices)

Used for:

- Codex discovery through `.agents/skills`, explicit `$luck-inquisitor` invocation, and `agents/openai.yaml` with `allow_implicit_invocation: false`.
- Keeping host-specific metadata separate from the shared review instructions.
- Making stopping conditions explicit so concise output does not become premature stopping or repeated clarification.

The revised rhythm checks available evidence first, continues independent findings, respects acknowledged tradeoffs, and permits a review with no blockers. These are workflow choices, not claims of measured superiority for a particular model. See `tests/RESULTS.md` for what was actually tested.

## Anthropic Claude Code Skills

Source: [Claude Code Skills](https://code.claude.com/docs/en/skills)

Used for:

- Skill packaging as a directory containing `SKILL.md`.
- Command naming from the skill directory name, so `claude/luck-inquisitor/` installs as `/luck-inquisitor`.
- `disable-model-invocation: true` for manual, user-invoked workflows.
- Keeping the runtime skill concise and avoiding unnecessary supporting files.

## mattpocock/skills

Source: [mattpocock/skills](https://github.com/mattpocock/skills)

Adapted ideas:

- `zoom-out`: the useful motion of stepping one layer up from the current detail.
- `caveman`: an explicit ultra-compressed output mode.
- `to-prd`: the pattern of turning clarified conversation into an executable handoff document, adapted here as `to-brief`.
- `handoff`: the pattern of preserving context for continuation.

Changes made here:

- These are internal summon modules inside `luck-inquisitor`, not standalone copied skills.
- `to-brief` does not publish to an issue tracker.
- `to-brief` does not invent missing decisions; unknowns become `TBD`.
- `handoff` outputs in chat by default and writes a file only when the user explicitly asks.
- `caveman` must preserve safety warnings, uncertainty, necessary caveats, and the first plain-Chinese explanation of unfamiliar terms.

## psenger/ai-agent-skills

Source: [psenger/ai-agent-skills](https://github.com/psenger/ai-agent-skills)

Adapted ideas:

- `design-critique` question patterns as critique seeds.
- Structured handoff / context snapshot thinking.

Changes made here:

- The six critique questions are optional seeds, not a required checklist.
- The adaptive engine still decides which question, if any, fits the current target and risk.

## obra/superpowers

Source: [obra/superpowers](https://github.com/obra/superpowers)

Adapted ideas:

- Fresh or independent context can reveal blind spots that the current conversation may miss.
- Subagents can be useful as separate eyes.

Changes made here:

- Subagents are off by default.
- Subagents are independent reviewers, not judges and not parallel implementers.
- The skill does not default to parallel execution.

## wdkns/wdkns-skills

Source: [wdkns/wdkns-skills](https://github.com/wdkns/wdkns-skills)

Adapted idea:

- Subagents should require explicit user request rather than automatic spawning.

Applied here:

- `luck-inquisitor` only uses subagents when the user explicitly asks for subagents, parallel review, or independent reviewers.

## agent-review-panel

Source: [agent-review-panel](https://github.com/wan-huiyan/agent-review-panel)

Reviewed but not adopted.

Reason:

- A fixed multi-role debate panel is too heavy for this skill's "fewest sufficient methods" guardrail.
- This skill keeps review methods as an open toolbox and avoids default heavy panels.

## User-Originated Design

The following pieces come from the user's own task books, review feedback, and decisions:

- The purpose: move a cross-domain user from unknown unknowns toward the target field's professional baseline.
- Summon-only activation and no automatic loading.
- The six fixed guardrails: stop at the goal, rank severity, separate patch-level and generation-level issues, split honestly, use the fewest sufficient methods, and make reasons falsifiable.
- The adaptive engine: grow the review shape from target, intent, context, domains, evidence, structure, and method.
- Honest split between measurable checks, user taste/feel, and professional safety domains.
- Existing-wheel comparison as a way to ask better questions, not to define the correct answer.
- Path-giving: order of steps, usable wheels, beginner traps, and the "enough" line.
- The boundary with `grill-with-project-docs`: this skill does not copy, call, depend on, or rebuild that external sibling skill.
- The decision to include four explicit internal modules in this runtime: `zoom-out`, `caveman`, `to-brief`, and `handoff`.
