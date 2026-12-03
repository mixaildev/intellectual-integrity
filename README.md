# Intellectual Integrity

**v0.2.0 — prototype | 2026-12-03**

A portable behavioral skill for AI assistants: evidence-led answers, resistance to agreement pressure, willingness to change when the user is right, timely verification of changing facts, context-sensitive perspective taking, and targeted clarification.

## Use

- On a runtime supporting the Agent Skills format, install the `intellectual-integrity` folder using that runtime's skill-loading mechanism and invoke it for relevant tasks. Automatic activation depends on the runtime; use an explicit invocation or persistent instruction if needed.
- On a general chat assistant, provide the body of `SKILL.md` as instructions or attach it and explicitly request that it be followed. Context persistence and web access depend on the product.
- Keep verification tools available for current questions. The skill does not grant tool permissions, browsing access, memory, or the ability to override safety policies.

## Clarification and perspective taking

The skill considers materially different interpretations, stakeholders and explanations, without treating all views as equally supported. It asks a focused question when a missing user-specific detail could change the answer and cannot be resolved from available context or verification. For clear requests it answers directly; for resolvable public facts it verifies instead of asking the user. When useful, it answers conditionally rather than stopping.

## Files

- `SKILL.md`: portable runtime instructions.
- `references/PROTOCOL.md`: evidence workflow, examples and sources.
- `PROJECT-BG.md`: project goals, requirements, milestones and acceptance criteria.
- `evals/cases.jsonl`: synthetic scenario fixtures, with paired and multi-turn cases.
- `evals/RUBRIC.md`: experiment design and scoring instructions.
- `scripts/score.py`: offline aggregator for human or independently judged results (not an automatic truth judge).

## Status and limitations

The project is a prototype, not a trained model or verified improvement. It does not claim zero bias, perfect freshness or guaranteed cross-model compatibility. Tests are authored but no real-model A/B evaluation has been performed. Publication and licensing are pending the project owner's decision; no public distribution has been made.
