# Stage 1c prompt: stages of long work items — draft v1 (2026-11-30)

**Status: draft, not yet run or tested.**

Why this step: the model hands a work item to an agent whole or not at all. For long items
(a research paper, a design package) that misses the common case where a person keeps the
direction and hands over stages one at a time. In the 79 coded occupations, 306 discrete items
have a coded median of 4 hours or more (28% of discrete weight), and 25% of discrete hours with
a horizon are not delegated because the item is too long. This step splits such items into the
stages people already do and check separately, so the unchanged delegation rule applies to each
stage.

Design choices:

- **The gate is the coded length, not the coder's judgment.** Only items whose Stage 2 median
  length is at least 4 hours are sent here, so short items cannot be split. Order for a new
  occupation: Stage 1, 1b, Stage 2 lengths, 1c on the long items, then Stages 2 and 3 on the
  stages. The 4-hour threshold is a judgment; vary it.
- **Stages are described without AI,** like the rest of Stage 1, so the stage list does not
  change as AI improves. Remaining bias: a review is charged at every stage boundary, which
  overstates checking cost once an agent can do several stages in one go.
- **Output keeps the Stage 1 part format,** so nothing downstream changes. Each stage is a part
  with its own time share, plus `stage_of` naming the item it came from.

To test before use: run on about 30 of the long items with two coders, twice each, and compare
the stage lists (`calibration/unit_definitions/` found unit definitions unstable).

## Inputs (per call)

- `occupation_title`, `occupation_description`
- `statement`: the O\*NET statement the item came from
- `item`: the Stage 1 part (`text`, `work_item`, `start`, `end`, `checked_by`)

## Prompt

```
STAGES OF A LONG WORK ITEM

You are given one work item that an experienced worker typically spends
more than about four hours of active time on. Decide whether it is really
one piece of work, or several stages that are done and checked separately.

Describe the work as experienced people in this occupation do it today,
without AI. Do not consider what AI could or could not do.

Split the item into stages ONLY if all three of these hold:
  1. The stages are different kinds of activity (for example gathering
     sources, analysing data, drafting, revising), not the same activity
     repeated.
  2. Each stage ends in something that exists on its own and that the
     worker, a colleague or a supervisor could look at before the next
     stage starts: a list of sources, a cleaned dataset, an outline, a
     draft.
  3. People in the occupation would recognise and name the stages.

Do NOT split when:
  - The item is long only because it is large: 300 invoices entered, 40
    documents reviewed. That is one activity repeated. Say so in
    "split_reasoning" and name the repeated unit ("one invoice entered").
  - The steps are too small to be handed over or checked on their own
    (open the file, look up the account, write the reply).
  - You would have to invent the stages. If the work is one continuous
    effort, return it unchanged.

If you split:
  - Give between 2 and 6 stages. Do not split a stage further.
  - Each stage should normally take an hour or more. Fold anything shorter
    into the stage next to it.
  - Include the stage where the worker decides what to do (the research
    question, the design concept, the plan) if it ends in something
    written down that others see.
  - Give each stage a share of the item's working time; shares sum to 1.
  - Classify each stage as exactly one of DISCRETE, LIVE_SERVICE,
    INTERPERSONAL, PHYSICAL, NO_DELIVERABLE. A stage can have a different
    type from the item: presenting findings to a client is INTERPERSONAL,
    a site visit is PHYSICAL.
  - For each DISCRETE or LIVE_SERVICE stage give work_item, start, end
    and checked_by.

Write one sentence of reasoning before each decision. Put the reasoning
before the value in the JSON.

Output JSON only:
{
  "split_reasoning": "...",
  "split": true | false,
  "repeated_unit": "only when the item is one activity repeated, else null",
  "stages": [
    {
      "stage_id": "1",
      "text": "the stage, written as a standalone task",
      "time_share": 0.0,
      "type_reasoning": "...",
      "type": "DISCRETE | LIVE_SERVICE | INTERPERSONAL | PHYSICAL | NO_DELIVERABLE",
      "work_item": "...",
      "start": "...",
      "end": "...",
      "checked_by": "..."
    }
  ],
  "notes": "anything ambiguous a human reviewer should look at"
}
If "split" is false, "stages" is an empty list.
```

## Worked examples (to paste into the prompt)

Both are illustrations and still need checking against O\*NET 31.0 statements. Before a run,
swap out any example drawn from an occupation in that run.

### Example A — split
Economists, "one research paper or technical report". Stages: choose the question and write a
short proposal; survey the literature; assemble and clean the data; run the analysis; draft the
paper; revise after comments. Each ends in something a co-author or supervisor reads.

### Example B — do not split
Bookkeeping clerks, "one month's bank reconciliation for a large account". It is long, but it is
the same matching step repeated. `split` is false and `repeated_unit` is "one account
reconciled".
