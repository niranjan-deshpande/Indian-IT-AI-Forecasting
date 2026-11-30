# Delegable share: implementation plan for the paper

Drafted 29 Nov 2026 and rewritten 30 Nov 2026. This file is the copy of record. See `DECISIONS.md` for what we ran and what changed.

The plan follows the order of the paper. It explains what we do, why we chose it, and, where it matters, which alternatives we tried or considered. Choosing the coder models and specifying what would count against the model in the outcome test come first ([section 11](#11-decisions-still-open)).

**Settled** means we have agreed to a choice or are already using it. **Proposed** marks a recommendation awaiting agreement. **Open** means a decision is needed.

## 1. What we estimate

For each occupation and date, we ask how much working time a firm could save by handing work to an AI agent. The firm’s alternative is to have a person do the same work with AI assistance.

We report two measures.

- **Delegable share.** The share of the occupation’s hours spent on work where trying the agent is expected to save time.
- **Net saving.** The expected hours the firm saves after allowing for review time and failed attempts, as a share of the occupation’s hours.

**Settled.** Net saving is the headline measure. A job can have a high delegable share even if the agent rarely succeeds. In our model, a failed attempt adds only the time spent reviewing it, because the firm falls back to the assisted work it would have done anyway. So even a low chance of success can make an attempt worthwhile. For example, a six-hour software testing job with a 23% chance of success counted as 91% delegable, although most attempts would fail.

**Settled.** The firm decides whether to delegate by comparing against the assisted worker. Work the firm keeps with the worker therefore yields zero *additional* saving from delegation.

**Settled (30 Nov comment).** Beside the saving against an assisted worker, we report the saving against a worker with no AI. For each scored item, this combines the assistance saving κ and the saving from delegation, both expressed as shares of unassisted hours. Unscored work contributes zero to both figures. We keep the figures separate because the second relies on assistance estimates drawn from a handful of studies ([section 4](#4-inputs-set-from-published-studies)).

## 2. The model

The paper presents the full model and explains the reasoning behind its choices in some detail.

### When is it worth trying the agent?

A **work item** is one deliverable a worker finishes and hands over, such as a support ticket or a report. Suppose an experienced worker needs h hours to complete it without AI.

- **Assist.** The worker does the item with AI help. If assistance saves a share κ of the time, the worker spends (1 − κ)h hours.
- **Delegate.** An agent does the item and a person spends a + b·h hours reviewing it. The reviewer accepts the result with probability π(h). If they reject it, the worker does the item with AI help.

**Settled.** Try the agent when the expected time saved by an accepted output exceeds the time spent reviewing it.

```latex
\pi(h)\,(1-\kappa)\,h \;>\; a + b\,h
```

Against a worker with no AI, the saving on an item is the assistance saving if the firm keeps the item, and the assistance saving plus the gain from delegating if it hands the item over:

```latex
\text{kept: } \kappa h \qquad \text{delegated: } \kappa h + \pi(h)\,(1-\kappa)\,h - (a + b\,h)
```

An accepted output saves the full assisted time. A rejected output saves none of that time, and the firm pays the review cost either way. This is the simplest rule that captures the trade-off between reliability and checking time.

**Settled.** Review time has a fixed component a and a component b·h that grows with item length. A minute-long check can make delegation unattractive for a two-minute reply, so a purely proportional cost would make very short items too easy to delegate. A purely fixed cost would make a long report as quick to check as a short one.

### How likely is the result to pass review?

We match each item to the benchmark whose tasks most resemble it. The benchmark’s **horizon** H is the task length at which the best AI model at a given date succeeds half the time. We estimate acceptance by comparing the work item’s length with that horizon.

```latex
\pi(h) = \rho \cdot \frac{1}{1 + \exp\!\big(-\beta\,[\ln H - \ln(m\,h)]\big)}
```

Here β controls how quickly success falls as tasks get longer. The multiplier m makes the item effectively longer when it requires employer-specific knowledge. The factor ρ is the share of outputs that pass the benchmark grader that a firm’s reviewer would accept as they are.

**Settled.** Benchmark scores supply all estimates of AI capability. Different kinds of work can improve at different rates, so we use a benchmark for each kind. A reader can inspect whether the match makes sense. An LLM’s own estimate of how capable AI is would give us no comparable check.

### Worked example

Take a one-hour software item. Assistance saves 20% (κ = 0.2), and review takes four minutes plus 15% of the item’s length, or 13 minutes. The work requires a medium amount of employer-specific knowledge (m = 3). The benchmark horizon is four hours, β = 0.84, and ρ = 1.

The agent passes review with probability 0.56. That gives an expected gross saving of 0.56 × 0.8 × 60 ≈ 27 minutes. Review takes 13 minutes, so the firm delegates and saves about 14 minutes on net, or 23% of the original hour.

Changing only the item length shows why the firm delegates within a band.

| Item length | Chance of acceptance | Expected gross saving | Review time | Decision |
| --- | --- | --- | --- | --- |
| 2 minutes | 0.96 | 1.5 min | 4.3 min | Keep with worker. The fixed review time exceeds everything the agent could save. |
| 10 minutes | 0.85 | 6.8 min | 5.5 min | Delegate |
| 1 hour | 0.56 | 27 min | 13 min | Delegate |
| 8 hours | 0.18 | 70 min | 76 min | Keep with worker. The agent succeeds too rarely. |

The acceptance probability needed to break even is (a + b·h) / ((1 − κ)h). It starts high because the fixed review cost is large relative to a short item, then falls towards b / (1 − κ). The agent’s actual acceptance probability also falls with length. In the example the curves cross twice, giving the band.

### Live work with a customer

A firm cannot review a live conversation before the customer sees it. Instead, we model the firm as testing the agent on many simulated conversations and deciding whether to deploy it for that kind of work. The matched benchmark stands in for this test.

**Settled (agreed and coded 30 Nov, with a fixed bar of 85% until staff success rates are coded).** A kind of live work passes if the agent’s average success rate π̄ is within five percentage points of the firm’s staff on the same test, or better.

```latex
\bar{\pi} \;\ge\; \pi^{\text{human}} - 0.05
```

This allows the agent to perform slightly worse than staff. The earlier rule required estimates of the share of conversations audited afterwards and the penalty for a failed conversation. We could not source either input. The final choice of how to state the margin also appears in the decision list in section 11.

**Settled.** The test covers the whole mix of conversations. The firm delegates the entire kind of work if it passes, including the longer conversations. We use the benchmark’s grading directly for the simulated test and omit the reviewer discount ρ.

**Settled.** For a kind of work that passes, the saving on an item is π(h)(1 − κ)h. There is no review-and-redo step after the conversation, since the customer has already left. Some failed interactions still come back to a person, for example when a customer asks for one or calls again. We therefore count only successful interactions as saved time.

**Proposed.** Have the LLM coders estimate human success rates by kind of live work and check the estimates against benchmarks that report a human baseline. Until that is coded, report results at three thresholds.

| Outcome in the 30 Nov scratch run | 80% bar | 85% bar | 90% bar |
| --- | ---: | ---: | ---: |
| Mean saving across the 79 coded occupations | 13.8% | 12.9% | 12.2% |
| Customer Service Representatives | 38% | 20% | 18% |
| Telemarketers | 60% | 35% | 35% |

The earlier rule gave a mean saving of 13.2%. The threshold matters much more for the contact-centre occupations than for the mean.

### Which work gets scored?

**Settled.** The model covers work that produces a checkable result at a computer. Physical work, work where the interaction itself is the job (such as teaching, negotiating, or supervising), and work that produces nothing anyone checks all count as nondelegable.

### From one item to an occupation

**Settled.** A task includes items of many lengths. We fit a lognormal distribution to the coded 10th, 50th and 90th percentiles, then weight it by hours. A long item contributes more to working time than its count suggests. The task’s delegable share is the share of hours in items that pass the rule. Its net saving sums the expected savings on those items.

**Settled.** Use O\*NET importance ratings to combine tasks into an occupation, and report equal weights as well. O\*NET does not record hours by task, so the paper explains what both sets of weights represent. **Proposed.** Weight occupations by employment for the economy-wide estimate.

### What the model leaves out

The paper states what we omit and the direction of the effect.

- The model compares hours and leaves out the agent’s running cost and the worker’s wage. This overstates delegation, especially where wages are low.
- The quality rule is binary. The model gives no penalty to accepted work that is worse than what a person would have produced.
- The firm delegates an item whole or keeps it with the worker. Section 5 explains how the coding procedure handles long deliverables with stages that people already do and check separately.
- The model holds the organisation of work and demand for it fixed as agents improve.

### A sensitivity case we removed

**Settled (done 30 Nov).** We removed a case that widened the spread of every time estimate around its median, by a factor of 2.7 in logs. It was added when we thought the coders compressed times that much. The slope of true time on estimated time is 1.44, so the case over-corrected. Removing it left every other number unchanged.

## 3. Inputs estimated from data

The benchmark scores tell us how much AI can do. The horizons turn those scores into a measure of task length. The task list and its weights tell us how much each kind of work contributes to an occupation.

### Benchmark scores

For each of 34 benchmarks, we collect a random sample of 24 items, each AI model’s dated scores, and the grading method.

**Settled.** Take the best reported score for each model, regardless of the scaffold. A firm would also use the best setup available to it. **Proposed.** Use one cutoff date for all scores and record the scaffold with each entry so readers can see where setups differ.

### Turning a benchmark score into a horizon

A score tells us the share of benchmark items the model solved. To translate that into a length, we need an estimate of how long each item takes a person. The LLM coders estimate the time for the 24 sampled items ([section 5](#5-inputs-estimated-by-llms)). We solve for the horizon H that makes the average predicted success across those items equal the reported score.

```latex
\frac{1}{24}\sum_{i=1}^{24} \frac{1}{1+\exp\!\big(-\beta\,[\ln H - \ln t_i]\big)} \;=\; \text{score}
```

Here tᵢ is the median coded time for item i.

**Settled.** Use this method for every benchmark. Few report item-level results, and the calculation needs only the overall score. Fix β at 0.84, METR’s median from tasks with human baselines, and fit only H. Fitting β separately for each benchmark proved unreliable with 24 items.

The success curve is METR's time-horizon model. Fitting the horizon from an overall score with a fixed slope follows Kwa and Cheng (2025), who applied it to nine benchmarks outside METR's own. They report two cautions that apply to us. Against a full item-level fit on METR's tasks, the score-only fit was usually within 25% and always within a factor of 2. And it can be badly wrong when the horizon lies far from the benchmark's median item length, which is the case when a score is near 0% or near 100%. What we add is the source of the item times: they used times measured or estimated by people, and we use LLM estimates on both sides.

The observed score anchors the fit, but its time scale comes from the coders. Section 6 tests those time estimates.

### Bringing benchmarks to a common date

The latest scores range from March 2025 to November 2026. A benchmark that nobody has run recently would make AI look weak at that kind of work if we used its last score as today’s result.

**Current rule, reopened on 30 Nov.** Move each benchmark’s best observed horizon to the target date at one pooled growth rate. The median doubling time across benchmarks with at least four frontier scores is currently 3.4 months. We use the same rate to forecast one year ahead.

**Open (30 Nov comment).** Three observations motivated reopening the rule. Individual doubling times range from 0.8 to 15.6 months. For 20 of the 34 benchmarks, the latest score is more than six months old, so much of the estimate comes from assumed growth. Nine benchmarks have a top score of at least 90%, at which point the score barely pins down the horizon.

**Proposed alternative.** The Epoch Capabilities Index puts AI models on a common scale using many benchmarks. Regress each model’s log horizon on its index score, with a separate level for each benchmark and one slope per domain (software, computer use, text). For a past or current date, evaluate the fit at the best index score available by that date. For forecasts, extend the index’s own trend over time. This uses every scored model rather than just the latest model, allows different growth rates by domain, and gives past horizons directly.

There are three limits to this approach.

- It handles saturated benchmarks only by extrapolating. The fit uses scores between 10% and 90%, so a benchmark whose top score is above 90% gets its horizon from its domain's line, not from the score. That needs at least two or three models in the 10% to 90% range for the benchmark, and it assumes the line continues past the range where it was fitted.
- Each domain’s pace relative to general capability is assumed constant, so the method would miss a sudden acceleration in one kind of work.
- Many leaderboard entries pair a model with a specific agent setup and must be matched by hand to an index score. Our 853 scores have 644 distinct names.

**Proposed changes to the current rule.**

- Report an interval for the doubling time and test whether software, computer use, and text grow at different rates.
- Cap how far forward we move a score and show uncapped results in the appendix. One benchmark is currently moved 19 months and drives a whole occupation’s result.
- For past dates, use only scores available at the time and move them forward from their own dates. The outcome test in section 10 needs the horizons as they stood on each past date.

**Proposed: one rule for saturated benchmarks, whichever method wins.** A score tells us about the horizon only between 10% and 90%. So a benchmark's horizon is anchored at its last score in that range, and moved forward from that date by the chosen method (the pooled rate, the domain rate, or the index line). Scores above 90% are not used to compute a horizon. We use them as a check: the extrapolated horizon should imply a score at least that high. For each occupation we report the share of its result that rests on horizons extrapolated past saturation, and the share that rests on horizons longer than the benchmark's longest item. As a lower bound we also show results with those horizons frozen at their last informative value.

**Settled (30 Nov).** Choose the method by backtest. The backtest scores a prediction only where the realised score is between 10% and 90%, because outside that range the realised horizon is itself unreliable. For each benchmark, hide its last six months of scores and predict its latest frontier horizon using the pooled rate, a separate rate per domain, and the index method. Keep the method with the smallest error. The backtest is still pending.

### The task list and its weights

**Settled.** Use the O\*NET 31.0 task list and the importance ratings as within-occupation weights. Drop tasks with no rating. **Proposed.** Take occupation employment from the US Occupational Employment and Wage Statistics.

### Work with no usable benchmark

**Settled.** If an item’s match has no horizon, exclude it from the calculation and report its weight as uncovered. In a sensitivity run, use the second-best match instead. So far, the uncovered weight has been at most 6% of any occupation.

## 4. Inputs set from published studies

Five inputs are set outside the benchmark data and the LLM coding procedure. The paper gives them a short subsection with the evidence we have and points to the sensitivity analysis in section 7.

| Input | Central value | Evidence | Values for sensitivity analysis |
| --- | --- | --- | --- |
| Time saved by AI assistance (κ) | 0.20 for software, 0.12 for computer use, 0.25 for text | About five productivity studies of 2023–2025 models | 0–0.40 for software, 0.05–0.24 for computer use, 0.15–0.50 for text (upper ends are double the central value) |
| Steepness of the success curve (β) | 0.84 | METR’s median from human-timed tasks | 0.6–1.0 |
| Employer-specific knowledge (m) | 1 for low, 3 for medium, 10 for high | METR found outside contractors took 5–18 times as long as maintainers who knew the code | 5–18 for the high category |
| Reviewer strictness (ρ) | 1, and 0.5 for benchmarks graded by tests | One study found maintainers would merge about half of test-passing code changes | Both shown as headline rows |
| Live-service threshold | Human success rate less 5 percentage points | We have no source yet for the five-point margin. The human rate is to be coded. | 80%, 85%, and 90% |

**Settled.** Report reviewer strictness of 1 and 0.5 in two headline rows. We have evidence only for code. Assigning a different value to each domain would build an unmeasured difference into comparisons across occupations.

### How much time does assistance already save?

**Proposed.** Verify each assistance study before citing it. The current list was written from memory.

**Open (30 Nov comment).** The studies used models from 2023 to 2025. Our assistance savings are probably too low for today’s models and stay fixed even as the rest of the forecast changes. If the assisted worker gets faster, there is less time for delegation to save. A low κ therefore overstates the saving relative to assisted work and understates the total saving relative to unassisted work.

One option is to look for studies of 2026 models and raise the central values or ranges where the evidence supports it. Another is to let κ rise with general capability, for which we have no measured relationship. My preference is to update from studies and use an upper range wide enough to allow for growth.

The 30 Nov search turned up no clean study of 2026 models. METR tried to repeat its August 2025 developer trial, but developers would not submit tasks they did not want to do without AI. METR [judged the data unreliable](https://metr.org/blog/2026-02-24-uplift-update/). Its raw estimate was that tasks took 18% less time for returning developers (confidence interval from 38% less to 9% more) and 4% less for new developers. METR calls the estimate a lower bound. An [observational Microsoft study](https://arxiv.org/abs/2607.01418) of its early-2026 coding-agent rollout found about 24% more merged pull requests. Both results are near our software value of 0.20, with reasons to think the true effect is higher.

A scratch run shows what changes when we double κ for every item.

| Mean result | Baseline | With κ doubled |
| --- | ---: | ---: |
| Share of hours delegated | 40% | 37% |
| Saving against an assisted worker | 13.2% | 8.8% |
| Saving against a worker with no AI | 24.3% | 30.9% |

The share delegated changes relatively little. The choice of κ matters substantially for both savings figures.

Splitting long items into stages (section 5, step 1c) still leaves the assistance saving fixed. For both savings figures, report a κ range whose upper end is double the central value, and cite METR on why the assisted baseline can no longer be measured in its trial.

### How much does employer knowledge matter?

**Open.** The coders put almost every item in the medium category, so the three-level multiplier acts like a constant of 3. We can improve the question to separate items or use a single stated constant. I prefer the constant because we have no measurement of this effect for firm workers.

## 5. Inputs estimated by LLMs

The coders define the pieces of work, estimate how long they take to do and check, and match them to benchmarks. Section 6 tests each of those outputs separately.

### Rules for all coding steps

**Settled.** Ask coders how experienced people do the work today without AI. Keep them blind to what their answers feed, the model, benchmark scores, published times, and other coders’ answers. The aim is to keep their views about AI capability from influencing their descriptions of the work.

**Settled.** Take the median of three coders for numbers and the median or most common answer for categories. With three coders, a median needs no adjudication. Randomise the item order separately for each coder so any drift within a batch affects different items.

**Settled.** Use the same coders and time prompt for work items and benchmark items. The model uses the ratio of their times, so a common error cancels. In the pilot, a GPT coder gave benchmark times 1.7–2.4 times those from a Claude coder. Using different coder sets on the two sides would feed that difference directly into the ratio.

**Settled (your edit).** Run the final coders through the API. The pilot used local subagents. **Proposed.** Pin three model versions from three families, in place of two runs of one Claude model and one run of a GPT model. Two runs of the same model agree within a factor of about 1.25, so in the current trio the median is close to one model’s answer. Fix the coder set before testing because the results apply to that specific set.

### Step 1. Define what counts as one item

An O\*NET statement might be “Answer user inquiries regarding computer software or hardware operation to resolve problems.” Different coders could imagine different units of work from that sentence. Before asking how long anything takes, we agree on what someone is doing and where the item starts and ends.

The coder sees the occupation’s full task list and one target statement. It returns three things.

- Whether to split the statement, along with each part’s share of the statement’s working time.
- The type of each part (discrete deliverable, live service, interpersonal, physical, or no deliverable).
- For each discrete or live part, the work item (for example, one support ticket), its start and end, and who checks or relies on it.

**Settled rules for defining the unit.**

- **Use the handover people already use.** Find what goes into a queue, gets a ticket, or gets signed off. That is where both the production time and the review time have a clear meaning.
- **Split distinct activities or very different kinds of item.** Keep a statement together if “or” just describes several ways to produce the same deliverable.
- **Type the work by where it happens.** Data entry while the customer waits is live service. An earlier rule treated such steps as back-office work and put customer service at 9% live work. This rule puts it at 40%.
- **Keep each statement to its step in the workflow.** O\*NET can list talking to a customer, recording the conversation, and checking the fix in separate statements. Mapping each to “one call” would count the same work multiple times.
- **For ongoing work, use the items it produces.** For example, use one alert investigated.

**Settled.** Two coders from different families define the units. A third model adjudicates their disagreements, which cover about 30–40% of statements. We dropped an intermediate round where the coders saw each other’s answers because each family kept its original answer.

**Proposed.** At full scale, use a third independent coder and take the majority answer. Adjudicate only three-way splits. First check the rule against the roughly 500 disputes we already adjudicated.

**Settled.** Check for duplicates in a separate pass that shows all the parts of an occupation side by side. Coders seeing a single statement do not flag duplicates.

**Proposed additions.** State the batch size when work comes in batches. The pilot turned up invoice units that never said how many invoices were in a batch. When there are clearly different ways of doing an item, state what determines which one applies. In the pilot, for example, the age of a payroll correction determined who made it.

### Step 1c. Split long items into stages where appropriate

The model offers two choices for an item, assistance and full delegation. In practice, a person may keep direction of a long piece of work, such as an economist’s research paper, and hand off stages as they go. We represent this in the definition of the unit. Split long items into stages people already do and check separately, then apply the same rule to each stage.

We considered letting the worker split any item into chunks of a chosen size and dropped the idea. Most items are already small enough for the whole-item rule. The median discrete item takes 60 minutes, and 28% of discrete weight is in items that take at least four hours.

**Settled (30 Nov).** This step runs after step 2 has given a length for every unsplit item. Items with a coded median length of at least four hours go to the staging step, and the resulting stages then go through steps 2 and 3 like any other item. The draft prompt is `prompts/stage1c_stages.md` and is still untested. This gate covers 306 items in the 79 coded occupations, or 28% of discrete weight.

- Use coded length as the gate. Short items never reach this step.
- Split an item only if workers in the occupation would name the stages, the stages are different kinds of activity, and each ends in something a colleague could inspect on its own. For an item that is long because it combines 300 invoices, name the repeated unit and keep it out of staging.
- Return two to six stages, normally at least an hour each, and give each stage’s share of the item’s time. Type each stage independently. A client presentation within a larger reporting assignment, for example, counts as interpersonal work.
- Describe the stages as people work without AI. This keeps the stage list fixed as agents improve. Charging review at every stage boundary will overstate checking costs once an agent can do several stages in one pass.
- Vary the four-hour threshold, which is a judgement call.

**Proposed.** Before using the step, run it twice with two coders on about 30 long items and compare the stage lists. The earlier unit-definition pilot found that units could be unstable.

### Step 2. Estimate the features of each work item

For every discrete or live item, the coder sees the occupation, the original O\*NET statement, and the unit definition. It returns five inputs.

| Input | What the coder estimates | How the model uses it |
| --- | --- | --- |
| Length | The 10th, 50th and 90th percentiles of active minutes across items of this kind, for an experienced worker without AI, excluding waiting | Fits the distribution of lengths and integrates over it |
| Review time | How many minutes a competent colleague takes to check each of those three concrete items, excluding time to fix errors | Fits a + b·h to the item’s three points |
| Domain | Software, computer use, or text | Selects κ |
| Employer-specific knowledge | Low, medium, or high | Selects m |
| Human success rate (proposed, live work only) | The share of conversations an experienced worker would complete correctly under the matched benchmark’s standard | Sets the live-work threshold in section 2 |

**Settled.** Fit review time to each item’s own points. In the pilot, the review share did not vary with the cost of an error, so a table based on error cost would miss what mattered. Review share fell with item size, from 0.60 for small items to 0.12 for large ones. Ask about the three concrete items the coder has just described. An earlier question about a “trivially small item” gave unusable answers.

### Step 3. Match the work item to a benchmark

In the same pass, after estimating the features, each coder looks for the benchmark whose tasks best match the item’s inputs, actions, and success criteria. The coder sees shuffled one-line descriptions of 44 benchmarks with scores and times removed. It gives a best and a second-best match and rates each good, partial, or none.

**Settled.** Use the most common choice among the three coders and the lowest rating among those who chose it. Adjudicate three-way splits. Ask for features and matching in one pass. We tested whether seeing the benchmark list changed feature estimates and found no shift.

**Proposed.** Compute every result under the best and second-best match and flag items where the results differ widely. In the pilot, one task went from 0% saving to 34% depending on the benchmark, even though coders agreed in each case. Almost every match is rated partial, so the paper should show how much the results depend on it.

### Step 4. Time the sampled benchmark items

Use the same coders to estimate how long a person takes on each of the 24 randomly sampled items per benchmark. Each coder sees the full item text and a one-line description of the benchmark, then gives one time estimate and a range. Exclude items about security exploits.

### How to ask for time estimates

The time question has gone through the most testing. We tried and rejected five approaches.

| Approach | What the test showed |
| --- | --- |
| Sum a stage-by-stage breakdown | Raised estimates by roughly the same factor everywhere, with no improvement in accuracy for any kind of work |
| Ask for the typical time first | Produced almost the same number as the stage sum |
| Provide reference items with known times | Corrected the level within one benchmark, with little carryover to other kinds of work |
| Ask for pairwise comparisons against references | Ordered pairs about as well as direct estimates (49 versus 47.5 of 66) |
| Fit one correction on four sources and apply it to a fifth | Helped three sources slightly and hurt two |

**Proposed, pending section 6 tests.**

- Include a table of recorded times and ask for an explicit 10th-to-90th percentile range. On 70 items, the share of true times inside the range rose from 41% to 60%, with no clear cost to accuracy.
- Give a fuller description of the unit. Our coders currently see four lines, and Vivalt (2026) finds that longer descriptions of studies improve forecasts.
- List the ways people do the work, give each a share and a time range, then combine them into one distribution. This remains untested. The stage-sum result argues for caution.

## 6. How we test each LLM-estimated input

Test each input before combining it with the others. The paper should give readers enough to judge where each input is reliable and how large the errors are elsewhere.

### What counts as reliable?

The model compares a work item’s time with its benchmark’s horizon. Both depend on the same coders’ time estimates. If the coders underestimate both by the same factor, the ratio stays the same. If they underestimate one and overestimate the other, the ratio changes.

**Settled.** Judge results by kind of work, without pooling. The standard is similar bias on both sides of the comparison across kinds of work. Our claim can therefore hold even if the raw time estimates are biased.

A coder can appear to be wrong because it estimates a different unit from the one someone timed, or because its estimate for the same unit is wrong. **Settled.** When validating benchmark-item times, give the coder exactly what the timed person received. This keeps disagreements over what the unit is from obscuring bias. In ordinary coding we can provide our own task breakdowns. Mismeasurement common to both sides can cancel in the ratio.

### Protocol for every input

1. Fix the measures before running anything.
2. Split sources into validation and test sets. A source is a benchmark, dataset, or organisation. This keeps whole kinds of work out of prompt tuning.
3. Iterate only on validation and record every version tried.
4. Freeze the prompt and the coder models.
5. Run the test set once and report the results.

**Settled.** For time estimates, report four measures separately for each source.

| Measure | What it tells us |
| --- | --- |
| Level | Median ratio of estimated to true time |
| Spread of level | How much that median ratio differs across sources |
| Typical error | Median size of the miss, expressed as a factor |
| Range coverage | Share of true values in the coder’s stated range, with a target of 80% |

**Proposed.** Add stability under rewording. Compare estimates from two runs of the same prompt where the inputs have the same meaning. Measure stability by the ratio of the two estimates. The protocol does not yet specify a stability measure.

### Test 1. Time for one concrete item

This tests the benchmark side of the ratio. Give the coder the full text of one item and ask how long it takes, just as in production.

The validation set has 245 items from five sources. It contains 100 software tracker issues with logged time, 13 METR-timed tasks, 34 Terminal-Bench tasks, 48 SWE-bench issues, and 50 finance research questions. The held-out set has 100 office-document jobs and 100 tracker issues from other sites. No coder has seen it.

On validation, coders ranked items about as well as experienced developers forecasting their own work. Correlations within a source ranged from 0.42 to 0.72, compared with 0.64 for the developers. The level still ranged from 0.33 for tracker issues to 1.67 for finance questions, and only 44% of true times fell inside the stated ranges.

**Proposed changes before the next round.**

- Rebuild the tracker portions of validation and test with about 30 projects and three or four issues per project. The median issue took 120 minutes at one site and 1,200 at another. Five sites are too few to tell us the overall level for this kind of work.
- Report sources with recorded times separately from those where the reference is someone else’s estimate. Only 113 of the 245 validation items have recorded times. METR found that the SWE-bench figures were too low.

### Test 2. The range of times for a kind of work

This tests the work side of the ratio and is closest to production. Give the coder a short label for a kind of work, as in step 2, and ask for the 10th, 50th and 90th percentiles.

**Settled (30 Nov).** Compare against logs with many examples of the same kind of work. The validation sources are software process logs (CESAW and SiP), an IT service desk log (BPIC 2014), and a call-centre log (Technion). The test sources are a loan-application log (BPIC 2017), published service-desk averages, and tracker projects unused elsewhere. Compare the coded median with the logged median and calculate what share of logged items falls within the coded 10th-to-90th percentile range. The target is 80%.

### Test 3. Does the bias cancel?

**Settled (30 Nov).** Where a benchmark and logged work cover the same kind of work, compare the levels from tests 1 and 2 directly. If coders are 30% low on both software benchmark items and logged software work, the ratio is unbiased even though each estimate is biased. Software is currently the only domain with recorded times on both sides. State that plainly in the paper.

### Test 4. Review time

**Settled (30 Nov).** Ask the production review question for kinds of work with a published ratio of review time to production time. The coded ratio is the coder's review time divided by the coder's own length for the same item. Compare it with the published one. Examples are 0.21–0.28 for revising a translation, 0.29 for proofreading, 0.4 for reviewing a tax return, and published rates for code review. Split validation and test by profession.

### Test 5. Benchmark matching

**Settled (30 Nov).** There is no ground truth for which benchmark a work item most resembles. Give coders two differently worded descriptions of the same work and see whether the match changes. The paper describes this as a test of stability under rewording.

**Proposed (agreed in principle 30 Nov): a correctness check against Mercor's tags.** Mercor's benchmark map of the US economy (October 2026) tags each prompt of 29 benchmarks with the O\*NET tasks it resembles, using an LLM judge, and validates those tags against human expert tags on its own APEX benchmarks. For the benchmarks that are in both their list and ours, we take the O\*NET tasks they count as covered (at least five prompts) and ask whether our coders chose that benchmark as the best or second-best match. The expert-tagged APEX subset is reported separately, since it is the only part with human ground truth. Two limits: their tags run from benchmark to task and ours from work item to benchmark, so agreement is evidence and not proof; and we have not yet confirmed that the tags can be downloaded.

### Test 6. Unit definitions and work types

**Settled (30 Nov).** Run two checks. First, reword each O\*NET statement several ways and compare the units coders produce. Second, compare each occupation’s estimated shares of physical and interpersonal work with O\*NET’s work-context ratings, such as time spent using hands or in face-to-face contact. These ratings come from worker surveys, independently of our coders.

### Inputs without a direct test

We have found no ground truth for the time shares of parts of a split statement, the domain, or the employer-knowledge category. Vary those inputs in the sensitivity analysis. Two inputs added on 30 Nov also have no accuracy test planned: the human success rate for live work, which is reported at three fixed thresholds meanwhile, and the stage lists for long items, which get only the stability check in step 1c.

### What the paper reports

Give each input one table with validation and test results by source and the number of items. Where a direct test is unavailable, say so and report any indirect check.

## 7. From coded work to predictions

Once the work is coded, we apply the rule in section 2 to calculate the predictions.

### Results to report

Report net saving and delegable share for the economy and the 22 job families from the sample, and for single occupations only where the occupation is coded in full (the 79 so far). The sample of five statements per occupation is too thin for single occupations (section 8). Compare the measure with Eloundou’s exposure score for the same tasks and show where the two disagree.

**Proposed.** Report results as of today, one year ahead, and at every past date for which we have outcome data (section 10).

### How much do the results depend on the inputs?

**Proposed.** Report a range for each occupation. Recalculate the result many times, drawing new inputs each time.

- For each kind of work, draw a level error from the spread measured across sources in section 6, currently about a factor of 2. Draw an item-level error from the measured scatter.
- Switch each item to its second-best benchmark match with some probability.
- Draw the inputs set from published studies from the ranges in section 4.
- Redraw the sample itself: resample occupations, and statements within them, so that the ranges for job families and the economy include sampling error.

Report the 10th to 90th percentiles of the recalculated results. Show which input contributes most to the spread for each occupation so readers can see which assumption matters most.

**Settled.** Keep reviewer strictness in two headline rows, outside the uncertainty range. It moves every result in one direction, and readers should see the results for both values.

Put the ranges in the main results. The methodology points to the appendix for the full sensitivity analysis by input.

## 8. Coding a sample of the economy

The 79 occupations coded so far were picked by hand. To estimate results for the whole economy, we need a random sample with a design fixed before coding. O\*NET 31.0 has 18,838 task statements, around 1,600 of which we have coded.

### What it costs

In the pilot, one GPT coder cost about $0.70 for 56 statements across all steps, a little over one cent per statement. At that rate, the remaining 17,200 statements would cost about $215 for one coder and $650 for three. Other models cost more per token. Three coders on every statement would probably exceed the $500 in credits, which is one reason to sample.

**Settled (30 Nov comments).** Draw a random sample of 2,000 statements. Before committing to the run, put 20 of the sampled occupations (100 statements) through the entire pipeline and measure the actual cost per statement.

### How we draw the sample

**Proposed.** Draw occupations with probability proportional to employment. Within each drawn occupation, draw a fixed number of statements with probability proportional to their importance ratings. The plain average over sampled statements then estimates the employment-weighted, importance-weighted economy-wide figure without any further weighting.

For a fixed number of statements, we can cover more occupations or estimate each one more precisely. In the coded data, the standard deviation of saving across statements within an occupation was 16 percentage points, compared with 9 points across occupations. The economy-wide sampling error stays below 1 point across the splits considered, even at 100 occupations with 20 statements each. For individual occupations, a typical sample of five statements misses the saving by about 7 points. With 12 statements, the typical miss falls to about 4.5 points. With all 20 statements there is no sampling error.

**Settled (30 Nov).** Sample 400 occupations with five statements each, for 2,000 statements total. This supports estimates for the economy and the 22 job families. For individual occupations, use the 79 already coded in full. We expect to stop at 2,000 statements. If we expand, increase from five to ten statements per occupation before adding more occupations, which tightens the job-family estimates most.

The unit coder still gets the full task list for context at little cost. The duplicate check needs all parts of an occupation side by side, so skip it for the sample of five. Report how much it changed results in the 79 fully coded occupations.

At the pilot rate, three coders would cost roughly $75 for 2,000 statements and $150 for 4,000. Since other models cost more per token, run the pipeline trial first.

### When we run the sample

**Settled (30 Nov comment).** Restart validation with the API coders. Both the models and the way we run them will differ from the local subagent runs. The earlier results are pilot evidence that shaped the prompts. Carry over the validation and test items, the scoring scripts, and the prompt versions as candidates. The test sets remain clean because no coder has seen them.

Choose the models, rerun validation, freeze the prompts, run the test sets once, and then code the sample.

**Proposed.** Wait until the prompts are frozen and the test sets have been run before paying for full coding. A later prompt change could mean paying for the run twice. The unit-definition step can start once its own prompt passes the paraphrase test because it is independent of the time prompt.

### Cost and run tracking

**Settled.** Log every API call and its cost, with a hard cap on spending.

**Proposed.** Record the run, prompt version, and model version in every output row. Make it possible to resume a failed run without paying again for completed items.

## 9. Developing economies (deferred)

**Deferred (30 Nov).** The cross-country results wait until the US results are finished. They need more thought than the rest, for three reasons. The sample is drawn by US employment, so occupations that matter more in poorer countries are thinly covered. Task content is taken from US occupations, and a job with the same title may involve different tasks elsewhere. And the model compares hours without wages or the agent's running cost, which matters most where wages are low.

What we keep for that later stage: employment by occupation from the replication data of Prashant Garg's Global Automation Atlas (which Andrei pointed to), with International Labour Organization data as the fallback; a mapping from international occupation codes to the US codes; a country map set beside one built from Eloundou's score; and a variant of the rule that compares the agent's cost with the local wage. India's IT and BPO sector is the natural worked case, since its 17 occupations are already coded in full. Indian employment weights would come from the Periodic Labour Force Survey, used only as aggregate tables under the data agreement.

## 10. Testing the predictions against outcomes

Compare the model’s predictions with what people actually use AI for. The main data source is the Anthropic Economic Index. It maps real Claude conversations to O\*NET tasks and reports each task’s share of all use and the fraction of its use that is automation.

### What we learned from one month

On 17 November, we compared predictions for the 79 occupations with one month of Index data. The outcome was whether each task appeared in the Index.

| Measure | Rank correlation with appearing in the Index |
| --- | ---: |
| Our measure | 0.30 |
| A flag for whether we coded the task as done at a computer | 0.29 |
| Eloundou’s exposure score | 0.36 |

None of the measures predicted the automation share.

The model added very little to the computer flag in this snapshot. The distinctive prediction is about *when* work becomes delegable, which a single month cannot test. The snapshot also had limited room to separate tasks. A third of computer-based tasks had delegable shares above 0.9, making them hard to rank.

### The main test follows changes over time

**Proposed.** Write and commit the analysis plan before running it. Specify the outcomes, the comparisons, and the result that would count against the model.

**Proposed.** Use the four dated Index releases between August 2025 and May 2026. Compute each task’s delegable share on each release date using the horizons available then (section 3). Ask whether use and automated use rose first for the tasks whose delegable shares rose first.

Eloundou’s score and the computer flag are fixed over time, so they predict no ordering of those changes. If the model predicts the ordering, it adds information these comparison measures cannot provide.

**Proposed.** Repeat the single-month comparison on all occupations as a secondary result. Look for a second outcome source so the paper does not depend on one dataset.

**Settled.** Report the planned test whatever the result. If the model fails to beat the computer flag, describe the paper’s contribution as the method and the input-by-input validation.

**Open.** Agree on what result would count against the model and put it in the committed analysis plan.

## 11. Decisions still open

The first two decisions hold up the rest of the work. The list also includes proposals that would change an expensive step and decisions already resolved.

- [ ] **Coder models (section 5).** Use three models from three families or keep two Claude runs and one GPT run?
- [ ] **What counts against the model (section 10).** Specify the outcome test result that would do so.
- [ ] **Tracker issues (section 6).** Rebuild the validation and test sets with more projects and fewer issues per project? The test set is unused, so rebuilding it sacrifices no test results.
- [x] **Coverage (section 8).** Draw 2,000 statements at random, with five statements in each of 400 occupations.
- [ ] **Human success rates for live work (section 2).** Estimate the human rate for each kind of work or once per benchmark? Use a margin of 5 percentage points, as in the current rule, or 5% of the human rate?
- [ ] **Employer-knowledge multiplier (section 4).** Improve the question or use one stated constant?
- [ ] **Assistance saving (section 4).** Update it from studies of 2026 models or let it rise with capability?
- [ ] **Old scores (section 3).** Cap how far scores can be moved forward? If so, at what length?
- [x] **How to bring benchmarks to a common date (section 3).** Choose between the pooled rate, a rate per domain, and the Epoch Capabilities Index method by backtest. The backtest has yet to run.
- [x] **Human labels for 50 benchmark matches (section 6).** Leave out the labelling exercise and test matches by rewording only.
- [x] **Cross-country results (section 9).** Deferred until the US results are finished, together with the wage-and-agent-cost variant.
- [ ] **Saturated benchmarks (section 3).** Anchor each horizon at its last score between 10% and 90% and extrapolate from there?
- [ ] **Mercor's tags (section 6).** Confirm they can be downloaded before relying on the correctness check.
- [ ] **Draft deadline.** Set a date so we know how many tests in section 6 we can afford.

**Sources.**

- Kwa and Cheng (2025). [How Does Time Horizon Vary Across Domains?](https://metr.org/blog/2025-07-14-how-does-time-horizon-vary-across-domains/) METR, 14 July 2025.
- Mercor (2026). [A benchmark map of the US economy](https://www.mercor.com/research/labor-index/benchmark-map/). October 2026.
- METR (2026). [We are Changing our Developer Productivity Experiment Design](https://metr.org/blog/2026-02-24-uplift-update/). 24 February 2026.
- Vivalt, E. (2026). [Can Artificial Intelligence Forecast Treatment Effects in Economics?](https://evavivalt.com/papers/Can-AI-Forecast-Treatment-Effects-in-Economics.pdf) Working paper, revised 20 November 2026.

All other figures come from the project repository.
