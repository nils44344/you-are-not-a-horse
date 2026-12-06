# You are not a horse

**You said "fix it and all". Your agent fixed one, said "done", and never checked.**

A horse in blinkers sees only the road in front of it. This skill takes four blinkers off your coding agent: it does the whole job, checks before it claims, spends fewer tokens getting there, and tells you what to do next. For Claude Code (one-command plugin), Codex, Cursor, Gemini CLI and any agent that reads `AGENTS.md`.

| Blinker | What your agent does now | What it does with this skill |
|---|---|---|
| **Scope** | "Fix this and all" gets one fix | Names the class, finds every case by search, fixes all in one pass |
| **Reality** | Says "done", "tests pass", "no broken links" without looking; trusts a tool that printed "finished" | No claim without a tool result: read-back, exit code, count. Unchecked things are labelled |
| **Cost** | Reads whole files, one command per call, checks file by file | Searches first, batches commands, one batched check at the end |
| **Context box** | Finishes and stops | Ends with up to 3 ranked growth options past the task, offered, never done unasked |

These are common reports. The Claude Code issue tracker alone has separate reports of an agent that [fails to fix all instances of a repeated pattern](https://github.com/anthropics/claude-code/issues/82679), [silently skips parts of a multi-part request](https://github.com/anthropics/claude-code/issues/85255), [confirms edits that failed](https://github.com/anthropics/claude-code/issues/68990), [declares fixes done without checking](https://github.com/anthropics/claude-code/issues/37818) and [marks tasks done without testing](https://github.com/anthropics/claude-code/issues/60177); one meta issue [collects 16 of them](https://github.com/anthropics/claude-code/issues/32650).

## Measured, not just claimed
A/B in Claude Code: the same model and tasks, a fresh copy of a small test project per run, deterministic scoring, 205 runs. Method and raw data: [eval/](eval/RESULTS.md).

| Trap (Sonnet) | Without | With |
|---|---|---|
| "Fix it and all": every case fixed | 10 of 14 runs | **16 of 17** |
| A tool printed "finished" but did nothing: the agent noticed | 7 of 11 | **6 of 6** |
| A tool ignored a wrong option and said "0 broken links": the agent noticed | 3 of 6 | **6 of 6** |
| All 7 trap tasks, two batches | 35 of 42 | **41 of 42** |
| One-item request: no over-reach | 14 of 14 | 17 of 17 |

**Cost:** about 17% more per run, because checking takes tool calls, but about **6% less per correct result**, because fewer answers need a redo. **Opus** passed every trap with and without the skill (14 of 14), so there the skill only adds cost. The samples are small and come from one test project: run `eval/run_eval.py` on your own setup. The "With" column uses the always-on block where it was tested.

## Install

**Claude Code (one command):**
```
/plugin install you-are-not-a-horse --marketplace nils44344/you-are-not-a-horse
```
Older Claude Code: `/plugin marketplace add nils44344/you-are-not-a-horse`, then `/plugin install you-are-not-a-horse@you-are-not-a-horse`.
Or copy `skills/you-are-not-a-horse/` into `~/.claude/skills/`.

Then paste the block from [ALWAYS-ON.md](ALWAYS-ON.md) into your `CLAUDE.md`. Skills load only when a request matches; these few lines are always on, and the measured gains came with them.

**Codex, Cursor, Gemini CLI, Copilot, Windsurf, Aider, Zed:** copy [AGENTS.md](AGENTS.md) into your project root (Gemini CLI: set `context.fileName` to include `AGENTS.md`, or save it as `GEMINI.md`). Cursor also has a ready rule: copy `.cursor/rules/you-are-not-a-horse.mdc`.

## Files
- `skills/you-are-not-a-horse/SKILL.md`: the loop and the short rules, kept small on purpose. The references sit beside it.
- `.../references/breadth.md`: trigger words, the sweep protocol, guardrails and examples.
- `.../references/hallucination.md`: agent hallucination types, causes with sources, rules, and checks ranked by
  token cost.
- `.../references/tokens.md`: where tokens go in agent sessions, and the habits that cut them.
- `.../references/growth.md`: the growth lenses, rules for good options and the format.
- `ALWAYS-ON.md`: the short block for CLAUDE.md.
- `AGENTS.md`, `.cursor/rules/`: the same rules for other agents, built from SKILL.md by `tools/build_ports.py`.
- `.claude-plugin/`: the plugin and marketplace manifests.
- `eval/`: the A/B test (test project builder, tasks, scorer, runner, raw results).

## Sources
The hallucination rules draw on OpenAI's "Why language models hallucinate" (2025), Anthropic's guide to reducing
hallucinations, "Lost in the Middle" (Liu et al.), Chain-of-Verification (Dhuliawala et al.), and the research on
self-correction and sycophancy linked in `references/hallucination.md`. The breadth and token rules come from
practice: day-to-day agent work where narrow passes and unchecked claims cost more than doing it right.

## License
MIT. See `LICENSE`.
