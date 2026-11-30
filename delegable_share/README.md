# Delegable share

The share of an occupation's working hours that a firm would save by handing work to an AI agent
instead of having a person do it with AI help. The project goal and the four-step argument are in
the [repo README](../README.md). This file says where things stand and where each thing lives.

**New here? Read in this order:** the [repo README](../README.md) for the goal; this file for status and the file map; `IMPLEMENTATION_PLAN.md` for the method and every design choice; `DECISIONS.md` for what was run and changed, newest first; `prompts/RUNNING.md` before running any coder.

## Where things stand (30 Nov 2026)

| Step of the argument | Status | Where |
|--|--|--|
| 1. The model | Written and running. The running model differs from the spec in a few places (see the note at the top of `SPEC.md`). A small pilot found that results for one task can swing by 30 points depending on which benchmark it is matched to. | `SPEC.md`, `DECISIONS.md`, `calibration/unit_definitions/` |
| 2. Reliability of LLM inputs | Human time is tested on a validation set: the coders rank items about as well as human forecasters, but their level differs by kind of work by a factor of about 2. Review time, benchmark match and unit type are not yet tested. The test set is untouched. On 30 Nov we agreed to restart this validation with API coders; results so far count as pilot evidence. | `calibration/README.md` |
| 3. Predictions | 79 occupations coded (3 pilot, 10 + 7 IT/BPO, 16 comparison, 43 across the economy), snapshot of 10 Nov 2026. Next: a random sample of 2,000 statements (400 occupations, 5 each), coded once prompts are frozen. Cross-country results are deferred. | `page_text.md`, `coding/stage2/*/delegable/` |
| 4. Empirical validation | One exploratory pass against the Anthropic Economic Index: our measure predicts which tasks are used about as well as a "done at a computer" flag, and a little worse than Eloundou's score. The test over time has not been run. | `calibration/aei/NOTE.md` |

## Why a written-down model

The simple alternative is to ask an LLM, for each task, how likely a firm is to delegate it. That
is close to what Eloundou et al. do. It has two drawbacks that this project is built to avoid.

- **It is a black box.** We cannot see what the LLM assumed, so a reader cannot dispute one
  assumption and keep the rest.
- **It is not coherent across calls.** The LLM may assume different things for different tasks,
  or things that contradict each other once added up. That makes it hard to go from task-level
  answers to a forecast for an occupation or an economy.

Here the model of the firm's choice is fixed and stated, data supply what they can, and LLMs are
asked only narrow questions about the work (how long, how long to check, what it resembles). They
are never asked how capable AI is.

## How the model uses the inputs

A work item taking a person `h` hours is delegated when `π(h)(1−κ)h > a + b·h`: the expected hours
saved exceed the review hours. `π` is the chance the output is accepted. It depends on `h` relative
to the horizon `H` of the benchmark the item is matched to (the task length at which an AI model
succeeds half the time).

Sources of the inputs:

- **Data:** benchmark scores and their dates, the O\*NET task list and importance ratings.
- **Mixed:** each benchmark's horizon. Scores are data, but the horizon's scale comes from the
  coders' estimates of how long a person takes on the benchmark's items.
- **Set by us from published studies:** steepness of the success curve (0.84), the saving from AI
  assistance by domain (κ), the context multipliers (1, 3, 10), reviewer strictness (ρ), and the
  two live-service parameters (placeholders).
- **LLM-coded:** the units of work and their types, time shares, duplicates, human time per work
  item, review time, context category, domain, the benchmark match, and human time per benchmark
  item.

Human time enters through the ratio `h / H`, and both parts come from the same coders. A bias
common to all kinds of work cancels; a bias that differs between the work item and its benchmark
does not. This is why the calibration work judges results by kind of work.

**Two kinds of error in an LLM-coded input.** *True bias*: the estimate is wrong about the work.
*Mismeasurement*: the estimate is about a differently defined unit than the ground truth measured
(one email answered against one session clearing the inbox; an issue in a project that makes
issues small against one that makes them large). From the outside the two look the same, and
mismeasurement cannot be removed in general. What we can do is make definitions consistent across
the whole corpus, and, when scoring against ground truth, give the coder exactly what the timed
person was given.

## Files

| Path | What it is |
|--|--|
| `SPEC.md` | The model and plan as written on 9 Nov (v2). Read with the status note at its top. |
| `DECISIONS.md` | Dated log of every change since the spec, newest first. The authority on what the pipeline does now. |
| `PILOT_LESSONS.md` | Condensed lessons from the three-occupation pilot, with the pipeline table. |
| `IMPLEMENTATION_PLAN.md` | The method the paper will use, section by section, with each design choice marked settled, proposed or open (30 Nov). Start here for what is planned. |
| `PAPER_OUTLINE.md` | Planned structure of the final paper, with what exists for each section. |
| `page_text.md`, `page_text_long.md` | Text of the published results page and its longer version. |
| `prompts/` | Coder instructions. `RUNNING.md` says how coders are run. `benchmark_times_v{B..E}.md` are trial versions from the calibration work, none adopted. The two `.tex` files are prompt drafts for the note to Andrei. |
| `scripts/` | Pipeline code (units, features and match, benchmark item times, horizons, D and S, page build). |
| `data/` | O\*NET task lists for each occupation set, with Eloundou labels. |
| `benchmarks/` | Benchmark catalog, per-benchmark data and sources, fitted horizons (`HORIZONS.md`). |
| `coding/` | Raw coder outputs and combined tables by stage and run. `openai_ledger.jsonl` logs every OpenAI call. |
| `calibration/` | Tests of the LLM inputs against ground truth, and of the output against the Economic Index. |

## Rebuilding

Run from the repo root.

- Horizons: `python3 delegable_share/scripts/horizons.py main,bpo,comp --today 2026-11-10` (the benchmark item-time runs and snapshot date behind the current outputs; the date must equal `TODAY` in `delegable.py`). Run before `delegable.py`.
- D and S for a run: `python3 delegable_share/scripts/delegable.py <run> [units_csv]` (runs: `pilot_v4c`, `bpo_v1`, `comp_v1`, `more_v1`; the units table defaults to the pilot's, so pass the run's own `coding/stage1/<run>_final/` table for the others).
- Results page: `python3 delegable_share/scripts/build_page.py pilot_v4c bpo_v1 comp_v1 more_v1`. All four run names are needed. The builder borrows its template and helpers from `archive/03_health_check/` and `archive/01_pilot/`.
- Calibration tables: see `calibration/README.md`.

## Rules for LLM coding

- Work so far used Claude subagents as coders (Sonnet by default, Opus for adjudication), never the session's own model. For the final paper all coders run through the API (OpenRouter, Anthropic or OpenAI credits); the models and the set-up are not yet chosen, so ask before starting such a run.
- OpenAI calls go through `scripts/openai_client.py` (ledger, $80 project cap); GPT-6.1 Terra or Sol only.
- Benchmark items about security exploits are excluded.
- The calibration test set is not shown to any coder until the prompt is final.
