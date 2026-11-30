# Calibration: are the LLM-estimated inputs reliable?

Step 2 of the project's argument (see the [repo README](../../README.md)): test the inputs that
LLM coders supply against ground truth, and step 4: test the model's output against outcomes.
Started 16 Nov 2026. Nothing here has changed the production pipeline yet.

**Rule: the test set (`setA/items_test.jsonl`) has not been shown to any coder. Keep it that way
until the prompt is final. All iteration is on the validation set.**

## The planned tests

| Set | Question | Ground truth | Status |
|--|--|--|--|
| A | Is the coders' time for one piece of work right? | Logged or timed work: software tracker issues, METR tasks; others' estimates for Terminal-Bench, SWE-bench, finance questions | Validation run with five prompt versions. Test untouched. |
| B | Is the coders' *range* of times for a kind of work right? | Work logs (CESAW, SiP, BPIC 2014, Technion call centre) | Not started. Closest to what production asks. |
| C | Is review time right? | Published review-to-production ratios (translation, proofreading, tax, code review) | Not started |
| D | Does the output predict real use? | Anthropic Economic Index | One exploratory cross-section (`aei/`) |
| E | Does the benchmark match matter? | Leave one benchmark out, use the second-best match | Not started; `unit_definitions/` is a first look |
| F | Are unit definitions stable? | None needed: reword an O\*NET statement several times and check that the coder produces the same units | Not started. `unit_definitions/` compared two runs on the same wording, which is a different check. |

Candidate sources for each set are in `search/`.

**Two properties, not one.** We want the estimates to be *accurate* (the measures above, fixed on
16 Nov and judged by source: level, typical error, no source clearly worse, range coverage near
80%) and *stable*: a small change that should not matter (rewording, item order, a fresh run)
should not move them. Stability has no fixed measure yet. The pilot's one figure is that
independent re-runs of the length question differ by a factor of 1.17 (90th percentile 1.5).
Before the next prompt comparison, fix a stability measure alongside the accuracy ones, for
example the median ratio between two runs of the same prompt on reworded items.

**Candidate prompt not yet run: ways of doing the unit.** The coder lists the main ways an
experienced worker completes the unit, gives each a share of cases and its own 10th, 50th and
90th percentile time, and we combine them into one distribution. Draft in
`../prompts/time_estimation_appendix.tex` (Prompt 2). Two cautions from what we have seen:
version B's stage-by-stage breakdown raised every estimate without improving accuracy, so this
needs the same validation test before use; and the shares of cases are themselves LLM guesses
with no evidence behind them (`unit_definitions/RESULTS.md`).

## What we have found

**Set A, time for one item** (245 validation items; current prompt unless stated).

1. The coders rank items about as well as human forecasters. Correlation of log estimate with log
   truth is 0.79 across all items and 0.42 to 0.72 within a source. Developers forecasting their
   own issues in METR's 2025 study reached 0.64 (95% CI 0.52 to 0.73).
2. The level is off, and by a different amount for each kind of work. Median estimate ÷ truth:
   tracker issues 0.33, Terminal-Bench 0.83, METR tasks 0.99, SWE-bench 1.39, finance 1.67. The
   typical miss is a factor of 2.5, and would be 1.85 if each source's level were known.
3. Rewording the prompt moves all estimates together. Defining the time in full and summing stages
   (version B), then adding a "typical time for this kind of work" step (version C), raised every
   source and did not narrow the gaps between them. The coders' "typical time" was almost the same
   number as their stage sum.
4. One fitted correction does not transfer: fitted on four sources and applied to the fifth, it
   helped three slightly and hurt two.
5. Estimates are less compressed than feared. The slope of truth on estimate is 1.44 pooled
   (95% CI 1.29 to 1.58) and near 1 within most sources, so the old "stretch by 2.7" sensitivity
   over-corrects.
6. Ranges are too narrow: the truth is inside the stated range 44% of the time. A table of
   recorded times plus a 10th-to-90th percentile instruction (version E) raised this from 41% to
   60% on a 70-item sub-sample with two coders. Provisional.
7. Much of the level belongs to the setting. The median tracker issue took 120 minutes at one site
   and 1,200 at another, and the text does not reveal which.

**Limits of the yardstick.** Only 113 of the 245 items have recorded times. The tracker issues
come from five sites (two in the test set), too few to fix the level for that kind of work. The
set tests one concrete item with its full text; production asks for a spread from a four-line
label.

**Small pilots (GPT coder only, 23 Nov).**

- `pairwise_finance_pilot/`: comparing each finance question with two reference questions ordered
  pairs no better than direct estimates (49 against 47.5 of 66) and gave the same error after
  calibration (factor 1.83 against 1.90).
- `research_lookup_check/`: on the 13 METR tasks, pairwise judgments again matched direct
  estimates (57.5 against 59.5 of 78 pairs ordered correctly).
- `unit_definitions/RESULTS.md`: for four duties, re-defining the unit changed the predicted
  saving by up to 34 points. Nearly all of the largest gap came from which benchmark the raters
  matched the unit to, with the raters agreeing with each other.

**Set D, Economic Index** (`aei/NOTE.md`, 17 Nov, exploratory). Across 1,423 tasks, D correlates
0.30 with whether a task appears in the Index; a plain "coded as done at a computer" flag gets
0.29 and Eloundou's score 0.36. Nothing predicts the automation share of use. The model's
distinctive claim is about timing, which a single cross-section does not test.

## What to do next

Superseded in part on 30 Nov: validation restarts with API coders, and the tests are specified in
`../IMPLEMENTATION_PLAN.md` section 6. The list below is the earlier plan.

1. Rebuild the tracker-issue part of Set A as many projects with a few issues each, in both
   validation and test (needs the user's go-ahead because it changes the test set).
2. Run Set B, since it asks the production question.
3. Run the Economic Index test over its four dated releases, with outcomes fixed in advance.
4. Test review time (Set C) and the benchmark match (Set E).
5. Run the paraphrase test of unit definitions (Set F) and the ways-of-doing-the-unit prompt on
   the validation set, with a stability measure fixed first.

## Files

| Path | What it is |
|--|--|
| `setA/items_val.jsonl`, `items_val_all.jsonl`, `items_val_sub.jsonl` | Validation items: 163 new, all 245 (with the original 82), and the 70-item sub-sample |
| `setA/items_test.jsonl` | Test items (100 office-document jobs, 100 tracker issues). Not yet used. |
| `setA/VERSIONS.md`, `VERSIONS_sub.md`, `SCORE_val.md` | Result tables: versions A to C on all items, A to E on the sub-sample, and the correction test |
| `scripts/` | `fetch_jira.py`, `build_setA.py` build the sets; `score_setA.py`, `compare_versions.py`, `compare_sub.py`, `decompose.py` score them. Run from `delegable_share/` with `python3 -I`. |
| `reverse_reg.py` | Slope of truth on estimate for the original 82 items |
| `aei/` | Economic Index comparison (`compare.py`, `NOTE.md`, `RESULTS.md`) |
| `unit_definitions/`, `pairwise_finance_pilot/`, `research_lookup_check/` | The small pilots; each `study.py score` rebuilds results from saved responses without API calls |
| `search/` | Research notes on candidate ground-truth sources |
| `*/raw/` | Downloads, not tracked by git |

Coder outputs for Set A are in `../coding/bench_times/` (`setA_val`, `setA_val_B`, `setA_val_C`,
`sub_D`, `sub_E`); the prompts are `../prompts/benchmark_times*.md`.
