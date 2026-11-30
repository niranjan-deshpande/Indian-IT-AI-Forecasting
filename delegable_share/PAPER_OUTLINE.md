# Planned structure of the paper

Niranjan's outline of 29 Nov 2026. The right-hand column says what exists for each part.

| Section | Content | What we have |
|--|--|--|
| **Introduction** | What we do: use LLMs to forecast how the delegable share will change. Why a whiter-box method than the usual one: consistency, generalising to macro trends, assumptions that can be audited. Frame the LLM's role as a synthetic randomised trial, drawing on Vivalt (2026) and related work. | Motivation in `README.md`; reference in `../README.md` |
| **Methodology 1: the model** | Write the model down and convince the reader it is a good one. | `SPEC.md` section 2, with the changes in `DECISIONS.md` |
| **Methodology 2: parameters from data** | How each data-estimable parameter is estimated. | Benchmark scores, horizons and the doubling time: `benchmarks/HORIZONS.md`, `scripts/horizons.py` |
| **Methodology 3: parameters from LLMs** | The procedure for the rest, with validation and held-out test results **for each parameter separately**, not for the model as a whole. | Procedure: `prompts/`, `PILOT_LESSONS.md`. Results so far for human time only: `calibration/README.md`. Test set unused. |
| **Results 1: predictions** | The model's predictions across the economy, with many charts and the interesting findings. | 79 hand-picked occupations: `page_text.md`. Not yet the whole economy. |
| **Results 2: developing economies** | A section on developing economies, the focus of the SPAR project. | Deferred on 30 Nov until the US results are finished (see `IMPLEMENTATION_PLAN.md` section 9). |
| **Results 3: against ground truth** | How the predictions compare with the outcome data we have. | First pass against the Anthropic Economic Index: `calibration/aei/NOTE.md` |

## Agreed additions (29 Nov 2026)

- **Parameters set by judgment.** Five numbers come neither from data nor from LLM coding (the
  steepness of the success curve, the assistance saving, the context multipliers, reviewer
  strictness, the live-service parameters). They get a short subsection in the methodology, which
  points to the sensitivity analysis.
- **Sensitivity analysis.** It lives in the results, or in an appendix if it runs long. It covers
  the judgment parameters and what the measured errors in the LLM-coded inputs do to the
  delegable share.
- **Testing the "over time" claim.** Results 3 includes a backtest: the model's delegable share at
  past dates against the Economic Index's dated releases, with outcomes fixed before running it.
- **Coverage.** "Everything in the economy" means coding several hundred more occupations. Andrei
  has provided $500 of API credits through OpenRouter, which can pay for this. How those credits
  fit the current coder set-up (Claude subagents plus GPT through `scripts/openai_client.py`) is
  still to decide.
