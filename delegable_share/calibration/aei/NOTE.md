# Our measure against the Anthropic Economic Index: first pass (17 Nov 2026)

**Short version.** Our delegable share tracks which tasks people actually use Claude for about as
well as a simple "can this be done at a computer?" flag, and a little worse than Eloundou's score.
Adding our measure to Eloundou's improves the fit only slightly. Nothing, ours or theirs, predicts
how much of a task's use is automation. This is exploratory: one night, 79 hand-picked occupations,
and no choices fixed in advance except the primary outcome.

![correlations](correlations.png)

## What I compared

- **The Index.** The June 2026 release maps real Claude conversations from April and May 2026 to
  O\*NET tasks. For each task it gives the share of all use, and the share of that use that is
  automation (the person hands the work over) as opposed to working alongside Claude. There is one
  file for Claude.ai and one for business use through the API.
- **Ours.** The base-scenario delegable share D and net saving S for the 1,556 tasks in our 79
  coded occupations. Tasks we coded as physical, interpersonal or without a deliverable have D = 0.
- **Eloundou's.** Their exposure score β for the same tasks, in two versions: from human labels and
  from GPT-4 labels.

About 450 of our tasks appear in the Index. The Index drops tasks with too little use, so I treated
the rest as zero use.

## What we found

All figures are rank correlations across tasks, with 95% intervals from resampling occupations.

| Outcome | Tasks | Our D | Our in-scope flag only | Eloundou β (human) | Eloundou β (GPT-4) |
|---|---|---|---|---|---|
| Task appears in the Index, Claude.ai | 1,423 | 0.30 (0.23 to 0.36) | 0.29 (0.23 to 0.35) | 0.36 (0.31 to 0.42) | 0.36 (0.29 to 0.42) |
| Share of all use, Claude.ai | 1,423 | 0.22 (0.16 to 0.28) | 0.23 (0.19 to 0.28) | 0.29 (0.25 to 0.34) | 0.26 (0.20 to 0.32) |
| Automation share of use, Claude.ai | 393 | −0.07 (−0.17 to 0.04) | 0.03 (−0.09 to 0.15) | −0.15 (−0.26 to −0.04) | 0.15 (0.04 to 0.26) |

The API file gives the same picture (full tables in `RESULTS.md`).

1. **Our measure does predict use, but the model is not what does the predicting.** D correlates
   0.30 with whether a task shows up in the Index. A yes/no flag for "we coded this task as doable
   at a computer" gets 0.29. So almost all of the signal comes from the first classification step,
   and the delegation model on top of it adds very little here. Among the in-scope tasks alone, D
   correlates 0.13 with appearing in the Index and Eloundou's β correlates 0.25.
2. **Eloundou's score does somewhat better, and ours adds little to it.** Eloundou's two scores
   together explain 16.6% of the rank variation in which tasks appear. Adding D and S raises that
   to 17.5% (gain 0.9 points, interval 0.2 to 2.3). Going the other way, adding Eloundou to ours
   gains 8.1 points.
3. **Nobody predicts the automation share.** This was the outcome I chose as primary, because D is
   a claim about handing work over. D shows no relationship. Eloundou's two versions point in
   opposite directions, which suggests noise more than signal.
4. **One input agrees well.** Our coders' task lengths correlate 0.63 (0.55 to 0.70) with the
   Index's "time without AI" on 403 tasks. Our lengths are about a third of theirs, but we time one
   work item and they time whatever the user asked for, so the levels are not comparable. Both are
   LLM estimates, so this shows two instruments agree, not that either is right.
5. At occupation level the pattern is the same: correlation with the occupation's share of use is
   0.39 for D and 0.60 for Eloundou's β (79 occupations, no intervals computed).

## Why I would not read this as "the model is wrong" yet

- **Use is not the same as delegability.** Which tasks appear in the Index depends on who uses
  Claude and how common the task is in the economy. Our model says nothing about either.
- **D has little spread today.** A third of in-scope tasks have D above 0.9, because current
  benchmark horizons are long compared with most work items. A measure that says "nearly everything
  at a computer is delegable now" cannot rank those tasks.
- **The model's distinctive claim is about timing.** It says which tasks became delegable when, as
  horizons grew. A cross-section in one month does not test that. The Index has four dated releases
  (August 2025 to May 2026), and our model produces D by date, so we can ask whether use and
  automation rose first in the tasks whose D rose first. I think this is the fairer test.
- **The automation share may be a poor outcome.** It is one classifier's label of conversation
  style, and I found no validation of it.
- **79 occupations chosen by hand** is a restricted sample.

## What I would say to Andrei

- We ran the check he asked for. On a first pass, the explicit model does not beat Eloundou at
  predicting use; it roughly matches a one-question screen. This is the "mortgage world" case he
  described: more transparent, not yet more accurate.
- It fits what we found on the timing test: breaking a judgment into parts did not by itself make
  the LLM more accurate. So the layer 1 claim should be about testing each part against known
  answers, not about decomposition as such.
- The next test should use the model's time dimension, with outcomes and cut-offs fixed in advance,
  and ideally on all occupations (a use for the BlueDot money).

## Files

`compare.py` (rerun with `python3 -I calibration/aei/compare.py` from `delegable_share/`),
`RESULTS.md` (all tables), `tasks_joined.csv`, `occupations_joined.csv`, `correlations.png`.
The raw Index files are in `raw/` and are not tracked by git. Nothing is committed.
