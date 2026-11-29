# AI and work: the delegable share

Research for SPAR (Fall 2026), supervised by Andrei Potlogea. The project began as a study of what
AI is doing to jobs at India's IT-services and BPO firms. Since November 2026 the active work is a
general measure, the **delegable share**: for each task in an occupation, the share of working
hours a firm would save by handing the work to an AI agent instead of having a person do it with
AI help.

## Current goal (as of 29 Nov 2026)

Forecast the delegable share accurately over time. The argument we want to be able to make has
four steps:

1. **The model is right.** A firm delegates a piece of work when the expected hours saved exceed
   the review hours. The model is written down in full, so each assumption can be disputed.
2. **The LLM-estimated inputs are reliable.** Inputs that no dataset provides (how long a piece of
   work takes, how long it takes to check, which benchmark it resembles) are estimated by LLMs.
   We test those estimates against ground truth where it exists.
3. **Predictions.** The model gives a delegable share for each task and occupation at each date.
4. **Empirical validation.** We compare the predictions with outcomes we did not use, for example
   the Anthropic Economic Index.

Part of the framing is that LLMs are asked to do something like a synthetic randomised trial: to
predict a measured quantity (a treatment effect, or here a time) before seeing it. There is
evidence that LLMs do this well. Vivalt (2026) had LLMs forecast treatment effects from
pre-registrations, scored against results released after the models' cut-off dates (1,459
questions from 36 papers): the median absolute error for the most recent model was 0.053 standard
deviations, better than simple benchmarks, and the 10th-to-90th percentile intervals had roughly
their stated coverage. Step 2 is where we check whether the same holds for our inputs. So far it
holds less well: our coders' ranges cover the truth 44% to 60% of the time, and they see far
thinner descriptions than a pre-analysis plan (Vivalt finds longer protocols give better
forecasts).

Vivalt, E. (2026). "Can Artificial Intelligence Forecast Treatment Effects in Economics?" Working
paper, first version 28 Oct 2026, revised 20 Nov 2026.
<https://evavivalt.com/papers/Can-AI-Forecast-Treatment-Effects-in-Economics.pdf>

Indian IT and BPO is now one application of the measure, not its main subject.

## Folders

| folder | what it is |
|--|--|
| [`delegable_share/`](delegable_share/README.md) | The active work: model, LLM coding pipeline, benchmark data, results, and the calibration tests. Start with its README. |
| `docs/` | The published site (GitHub Pages serves it at https://niranjan-deshpande.github.io/Indian-IT-AI-Forecasting/). The pages are generated; edit the text files and rebuild. |
| [`archive/`](archive/README.md) | The four earlier stages (pilot note, two questions, sector health check, θ model) with their firm data and scripts. Not being developed. |

## Published pages

- [Delegable share](https://niranjan-deshpande.github.io/Indian-IT-AI-Forecasting/delegable-share.html) (results snapshot of 10 Nov 2026), text in `delegable_share/page_text.md`.
- Earlier pages (research note, two questions, health check, θ model): see `archive/README.md`.

## Data agreements

PLFS unit-level data (in `archive/data/sources/plfs/`, not tracked by git) were obtained under a
MoSPI data-access agreement: only aggregates leave that folder, results cite PLFS (MoSPI), and any
publication using them is sent to nssunit.dsdd@mospi.gov.in.
