# Choosing the API coders: a small trial on validation items

Written 30 Nov 2026, before any trial call was made. This is a rough first look (user's
request), meant to inform the open decision on coder models (IMPLEMENTATION_PLAN section 11).
It is not the restarted validation. That comes after the coders are chosen.

## What we run

- **Items.** The 70-item validation sub-sample (`calibration/setA/items_val_sub.jsonl`):
  - 30 Jira issues, with times the developers logged
  - 13 METR tasks, timed
  - 10 Terminal-Bench 2 tasks, with the authors' expert estimates
  - 9 finance questions, with reported times
  - 8 SWE-bench Verified issues, with annotator buckets

  These are the items the earlier prompt versions were compared on, so the subagent coders'
  version-E results are a reference point. The test set is not used.
- **Prompt.** Version E (`prompts/benchmark_times_vE.md`): a table of recorded times plus a
  10th–90th percentile range. One item per call.
- **Models**, all through OpenRouter, each at its provider's default reasoning effort, sent
  explicitly so it is recorded:

  | Model | Reasoning effort |
  | --- | --- |
  | GPT-6.2 Sol | medium |
  | GPT-6.1 Terra | medium |
  | Claude Sonnet 5.5 | high |
  | Claude Haiku 5.5 | medium |
  | DeepSeek V4.1 Flash | high |
  | Gemini 4 Hydrogen | medium |

- **Repeat.** A second independent call on a fixed random 20 of the 70 items, for each model.
- **Cap.** $15 for the whole trial.

## Measures, fixed before running

Each measure is computed per model and per source. The definitions are those of
`calibration/scripts/compare_sub.py`, so the results compare with the earlier versions. For
SWE-bench, the true time is the geometric midpoint of the bucket, with open ends set to 5 and
480 minutes.

| Measure | Definition |
| --- | --- |
| Level | Median of estimate ÷ true time. Also the spread of the level across the five sources (standard deviation of log level, shown as a factor). |
| Typical error | Median absolute log ratio, shown as a factor. Also its mean over sources. |
| Correlation | Correlation of log estimate with log truth. |
| Range coverage | Share of point-time items whose true time lies inside the stated range (target 80%). Also the share above the range (target 10%). |
| Stability | On the 20 repeated items, the median factor between the two calls. The pilot's figure for the subagents was 1.17. |
| Practical | Share of calls needing a re-sample, cost per item, output tokens per item. |

## How we read it

No mechanical rule. With 8 to 30 items per source, differences in level of less than about a
factor of 1.3 between models are within noise.

What matters most for the model is the spread of level across sources. A bias common to
every kind of work cancels in h/H, but a bias that differs by kind of work does not.

A cheap model is good enough if it is about as accurate and as stable as the expensive one
from its family.

We also look at the median of candidate trios, because the pipeline uses the median of three
coders.

## Addendum (30 Nov 2026, before running): reasoning check

In the trial, Sonnet 5.5 (effort high) used no reasoning tokens and Sol 6.2 (effort medium)
almost none. A one-item probe found that effort `xhigh` makes both reason. A reasoning token
budget had no effect on Sonnet.

- **Run.** The same 20 repeat items, Sonnet 5.5 and Sol 6.2 at effort `xhigh`, one call each.
- **Measures.** Three things:
  - **Shift.** The median factor between each item's `xhigh` estimate and its default
    estimate. It is compared with the factor between two default calls, ×1.00 for both models.
    We also report the median signed ratio, to see whether reasoning moves estimates in one
    direction.
  - **Accuracy on these 20 items**, under both settings: level, typical error, and range
    coverage for point times.
  - **Cost:** reasoning tokens and cost per item.
- **Reading.** If the shift is small (a median factor of about ×1.15 or less) and accuracy is
  no better, keep the default effort. It is the setting the trial tested, and it is cheaper.
  If reasoning clearly improves typical error or coverage, use `xhigh`. With 20 items, only
  large differences in accuracy can be told from noise.
