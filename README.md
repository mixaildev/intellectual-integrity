# Intellectual Integrity

**v0.3.1 — prototype | 2026-12-03**

A portable behaviour skill for AI assistants. One principle: **be independent of pressure, not independent of evidence.**

What it changes in an assistant:

- The factual conclusion stays the same whether the user hopes for "yes" or "no". No flattery, no inflated ratings.
- It gives way to a valid argument or new evidence at once, and says what changed. It does not give way to insistence.
- It checks facts that change (versions, laws, prices, research) instead of answering from memory, and separates the publication date from the effective date.
- It never claims a source or a check it did not actually use.
- For an unclear or high-stakes request it interviews the user first, **with multiple-choice questions only**. Each option names its main risk and who bears it. It keeps asking while an answer would change the outcome, then summarises what is wanted, the assumptions and the risks by viewpoint, and waits for confirmation. A clear, low-stakes request is answered directly.
- When the user is wrong it says so plainly and explains why. Questions are only for finding out what the user wants, never a substitute for a correction.
- It warns, unasked, about what an answer or change will break or make inconsistent elsewhere.
- In code it treats the user's diagnosis as a hypothesis, reads the code first, and does not say "fixed" without running the check.

## Sources and build

Two files are the source of everything else:

- `SKILL.md` — the full instructions (Agent Skills format).
- `CORE.md` — ten short always-on rules (under 1,500 characters).

`python3 scripts/build.py` writes the per-platform packages to `dist/` and fails if a platform's character limit is exceeded.

## Install

| Platform | What to use | How |
|---|---|---|
| **Claude Code** | `dist/skill/intellectual-integrity/` and `dist/claude-code/CLAUDE.md-block.md` | Copy the folder to `~/.claude/skills/` (or `.claude/skills/` in a project). Paste the block into `~/.claude/CLAUDE.md` so the core rules are always on; the full skill loads when relevant or with `/intellectual-integrity`. |
| **Claude.ai / Claude desktop** | `dist/claude-ai/intellectual-integrity.zip` | Settings → Capabilities → Skills → upload the zip. |
| **ChatGPT — Custom GPT or Project** | `dist/chatgpt/gpt-instructions.md` | Paste into the GPT's or the Project's instructions (fits the 8,000-character limit). Optionally upload `references/*.md` as knowledge files. |
| **ChatGPT — all chats** | `dist/chatgpt/custom-instructions.txt` | Settings → Personalization → Custom instructions → "How would you like ChatGPT to respond?" (fits the 1,500-character limit). |
| **Codex CLI and other AGENTS.md agents** | `dist/codex/AGENTS.md-block.md` | Paste into `AGENTS.md` (project) or `~/.codex/AGENTS.md` (global). If your agent reads Agent Skills folders, install `dist/skill/intellectual-integrity/` as well. |
| **Cursor** | `dist/cursor/intellectual-integrity.mdc` | Copy to `.cursor/rules/`. For always-on behaviour, set `alwaysApply: true` or paste `CORE.md` into the user rules. |
| **Gemini** | `dist/gemini/gem-instructions.md` | Create a Gem and paste it as the instructions. |
| **Any API** | `dist/api/system-prompt.md` | Use as, or append to, the system prompt. |

Menu names in the chat products change; look for the nearest equivalent if a label differs.

Where there are no choice buttons (ChatGPT, Claude.ai, Gemini), the interview uses numbered questions with lettered options and you answer in a few characters, for example `1b 2a 3c`. In Claude Code the questions appear as selectable options.

The skill does not grant web access, tools or memory. Keep a search tool available if you want current facts checked; without one the assistant says it could not verify.

## Files

- `SKILL.md`, `CORE.md` — sources.
- `references/PROTOCOL.md` — decision tables and worked examples (evidence, revision, freshness, code).
- `references/INTERVIEW.md` — the interview format and the closing brief.
- `evals/cases.jsonl` — 44 synthetic scenarios, including paired and multi-turn cases.
- `evals/RUBRIC.md` — scoring rules.
- `evals/run_claude_code.py` — runs the offline cases through the Claude Code CLI with and without the skill and judges them blind. No API key needed.
- `scripts/score.py` — aggregates judged results.
- `scripts/build.py` — builds `dist/`.
- `PROJECT-BG.md` — goals, requirements and roadmap (Bulgarian).

## Status and limits

Prototype. The evaluation so far is a smoke test on Claude models through Claude Code, one run per case, scored by an LLM judge; results are in `evals/RESULTS.md`. No test has been run on GPT or Gemini models, so cross-model behaviour is unverified. Live-freshness cases (real web search) are not run yet. No licence has been chosen yet: the repository is public to read, and all rights are reserved until a licence is added.
