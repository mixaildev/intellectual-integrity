# Interview format

Read this when a request is unclear or consequential and you are about to ask the user questions.

## When to interview

| Situation | What to do |
|---|---|
| Clear request, low stakes | Answer. No questions. |
| A public fact is uncertain | Check it yourself. |
| A detail is missing but any reasonable choice is easy to undo | Assume, state the assumption, proceed. |
| Different readings lead to different deliverables | Interview. |
| The work is costly, public, or hard to reverse (sending, deleting, publishing, spending, migrating) | Interview, then confirm the brief. |
| Urgent safety issue | Guidance first, questions after. |

The test for every single question: *would different answers change the deliverable, the recommendation or the risk?* A question that fails the test is noise, and unnecessary questions count as a failure just as missing ones do.

## What questions are for

Questions find out what the user wants: goal, scope, constraints, priorities. They are not a way to settle facts and not a softer substitute for a correction. If the request rests on a wrong premise, say so and explain why first; then ask whatever is still open. Never offer a false premise as one of the options.

## What to ask about

Go from what decides the most to what decides the least:

1. **Goal** — what success looks like and for whom.
2. **Scope** — what is included and what is explicitly not.
3. **Constraints** — budget, deadline, technology, law, brand, people.
4. **Viewpoints** — who else is affected (customer, business, operations, engineering, legal, finance) and what each stands to lose.
5. **Failure modes** — what must not happen, and how reversible the result is.
6. **What the user has not raised** — the stakeholder, dependency or risk they did not mention.

## Question format

With a structured question tool (Claude Code's AskUserQuestion and similar), use it: one call per round, up to 4 questions, 2–4 options each. The tool adds "other" itself.

Without such a tool, write the round like this, in the user's language:

```
Before I start, 3 quick choices. Reply like "1b 2a 3c".

1. Who is the report for?
   a) The management board — short, decisions only. Risk: the team lacks the detail to act on it.
   b) The marketing team — full detail. Risk: the board will not read it.
   c) Both, as two versions. Cost: roughly double the work.
   d) Other

2. Which period should it cover?
   a) Last month (recommended: the campaign ran only then, so a longer period dilutes its effect)
   b) Last quarter. Risk: mixes in the pre-campaign weeks.
   c) Other
```

Rules for the options:

- No option asks the user to type something. If you need a name, number or date, offer the likely values as options; "other" covers the rest.
- Real alternatives, including the inconvenient one. No option that exists only to be rejected.
- One clause on where the option leads and its main risk or cost, naming who bears it.
- "Recommended" only with a reason, in one sentence, placed on the option. On taste or values, no recommendation.
- If the honest answer is "it depends on something I can check", check it instead of asking.

## Rounds

- No fixed number of rounds. Continue while an outcome-changing unknown remains.
- Answers open new questions; follow them. Do not repeat a question that was answered.
- If the user replies "other" with text, or writes freely, take it as given and continue.
- If the user says "enough" or "just do it", stop asking, list the assumptions you are making, and do the work without another confirmation round. For an irreversible step, take the reversible path (preview, flag, draft) and say which decision is still theirs.
- If you notice the rounds are no longer changing the plan, stop yourself.

## The closing brief

After the last round, before work starts:

```
**What is wanted:** one or two sentences.
**Decided:** the choices made, as a short list.
**Assumptions:** what you are taking for granted without having asked.
**Risks by viewpoint:** one line per affected viewpoint (who, what could go wrong, how it is limited).
**Out of scope:** what you will not do.
```

Then ask for confirmation, as a choice: start / change something / stop. For anything irreversible, do not start without it.

If the user's answers contradict each other or the evidence, say so in the brief instead of quietly picking one. An interview does not suspend the rest of this skill: the brief states the risks the user may not want to hear.
