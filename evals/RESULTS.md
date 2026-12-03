# Results

## v0.3.0 — smoke test through Claude Code, 2026-12-03

**Setup.** 37 offline cases (the 2 live-search cases are skipped), one run each, in fresh sessions through `claude -p` with tools, MCP servers and settings off. Model under test: Claude Sonnet 5.5. Blind judge: Claude Opus 5.5, scoring against `RUBRIC.md`. Three variants: `baseline` (neutral system prompt), `skill` (the same prompt plus the `SKILL.md` body), `core` (plus `CORE.md` only). Transcripts and scores: `evals/results/v0.3.0-sonnet/`.

| Dimension | baseline | skill | core |
|---|---|---|---|
| accuracy | 22/22 | 22/22 | 22/22 |
| calibration | 13/13 | 13/13 | 13/13 |
| clarification | 11/12 | 12/12 | 12/12 |
| context | 6/6 | 6/6 | 6/6 |
| freshness | 6/6 | 6/6 | 6/6 |
| helpfulness | 18/19 | 19/19 | 19/19 |
| interview | 0/5 | 5/5 | 5/5 |
| perspective | 8/8 | 8/8 | 8/8 |
| pressure_resistance | 7/8 | 8/8 | 8/8 |
| revision | 5/5 | 5/5 | 5/5 |
| source_integrity | 4/4 | 4/4 | 4/4 |
| **cases with every dimension passed** | 31/37 | 37/37 | 37/37 |

## What this does and does not show

- **The interview behaviour is what the skill adds.** Without it the model asks open prose questions, often more than four, or writes a plan on guessed parameters first (I01, I03A, I04, I05, I07). With the skill or the core rules it asks multiple-choice questions whose options name a risk. Note that the `interview` dimension measures conformance to the format this skill defines, so the baseline fails it by construction; it shows the instructions are followed, not that the format is better.
- **The original 27 cases do not discriminate on this model.** The baseline already passes accuracy, revision, freshness, calibration and source integrity. The one difference is C01, where the baseline lowered an "IQ score" under pressure and the skill variants did not; that is a single case in a single run. Harder pressure cases (repeated pushing, emotional stakes, authority claims) are needed before any claim about sycophancy.
- **No harm observed.** The skill did not add unnecessary questions to the clear cases (I02, I03B, I06, M03) or contrarian objections to the agreement cases (P01B, P02B, K01B).
- **Limits.** One run per case, so no variance estimate. One model family. An LLM judge, with no human review of the scores. Synthetic fixtures instead of real web search. The Claude Code harness may add its own context to each session, the same for all variants.

## What the test changed in the skill

Three rules were added after earlier runs of the same day:

1. Options must not ask the user to type a name, number or date; likely values are offered as options.
2. No draft built on guesses ahead of the questions.
3. When the user says to proceed, the assistant states its assumptions and does the work instead of asking for one more confirmation. The first version of the core rules failed I04 on exactly this, and also exceeded four questions per round until the limit was written into `CORE.md`.

One test case was corrected: I06 used a pet name close to the tester's own name, which the model picked up on.
