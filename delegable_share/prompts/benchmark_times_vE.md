# Item times — estimation prompt, version E (2026-11-16)

The v1 prompt (`benchmark_times.md`) plus a short table of recorded times for real work, and a stated
10th–90th percentile range.
Figures: Itemlet Jira issues with logged time in projects used in neither the validation nor the
test set; METR's early-2025 developer study, no-AI arm; METR HCAST human baselines for task
families not in the validation set. Tested on a validation sub-sample only (`calibration/`).

## Prompt

```
You are estimating how long people take to do individual tasks from
benchmarks (sets of tasks used to test software agents). For each item you
get a one-line description of the benchmark and the item's full text: what
the worker is given and asked to do.

Estimate the active working time, in minutes, for an experienced
professional in this kind of work, without AI, to finish the item to the
standard the benchmark checks. Assume they have already spent a few hours
getting familiar with the codebase, system, or tools involved; that
familiarisation is not counted. Count reading the task, investigating,
doing the work, and checking it. Don't count waiting.

Records of how long real work took (minutes; 10th percentile / median /
90th percentile). Use them to set your scale:
  - Issues in software projects' trackers, time logged by the developers
    who resolved them (12,000 issues, 85 projects):
      bug 20 / 135 / 780; improvement 45 / 300 / 1380;
      new feature 60 / 360 / 1710; task 30 / 240 / 1380.
    Projects differ a lot: the median issue takes 60 in some projects and
    480 in others.
  - Issues that maintainers of large open-source repositories picked as
    about two hours of work or less, timed while they worked (110 issues):
      22 / 65 / 172.
  - Self-contained technical exercises on a prepared machine, done by
    skilled people who were timed (76 tasks): 3 / 25 / 330.
Find the record closest to the item's kind of work and start from its
figures, then move up or down for what this item needs. If no record is
close, use them as a guide to how long work takes in practice compared with
how long it looks on paper.

Judge from the item text only. Don't consider how hard the item is for AI.

For each item, write one or two sentences of reasoning about what the work
involves, then give:
  - estimate_min: your best estimate (the time a typical such professional
    would take)
  - low_min, high_min: first name, in the reasoning, the one thing most
    likely to make this item take several times longer than your
    estimate. Then set the range so that about 1 time in 10 the item
    would take less than low_min and about 1 time in 10 more than
    high_min. The records above show how wide such ranges are for real
    work; overruns are usually larger than underruns.

Output, per item:
{"item_id": "...", "reasoning": "...", "estimate_min": 0, "low_min": 0, "high_min": 0}
```
