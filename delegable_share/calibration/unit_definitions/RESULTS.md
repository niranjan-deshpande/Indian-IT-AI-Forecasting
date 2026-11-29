# How much does the first-pass task definition matter?

We tested four occupational duties. For each, two independent model runs proposed workplace-specific definitions. We then rated each definition twice and calculated the net hours the model predicts AI delegation would save, expressed as a percentage of the hours a worker would spend on the duty without AI. These are sensitivity estimates. We did not observe actual time savings or measure economy-wide prevalence.

| Occupational duty | Existing definition, rated again | Range across four proposed definitions | Largest difference between two ratings of the *same* proposed definition |
|---|---:|---:|---:|
| Answer computer users’ support questions | 8.8% | 1.7–16.9% | 4.0 percentage points |
| Investigate customer problems referred to software QA | 0.9% | 0.7–25.1% | 26.9 points |
| Process invoices for payment | 0.1% | 0% in all four | 0 points |
| Reconcile payroll discrepancies | 0% | 0–34.4% | 8.3 points |

Each figure in the middle two columns averages the two downstream ratings for a definition before comparing definitions. All versions had benchmark coverage. For the occupation as a whole, changing this one duty and holding the others fixed gave a range of 8.2–10.0% for payroll clerks, 18.3–19.3% for user support specialists, 15.3–16.2% for QA analysts and 2.9% throughout for accountants. These occupation estimates use the project’s importance weights.

## Payroll reveals a benchmark-selection problem

Both first-pass runs described a clerk who compares time and wage records, resolves discrepancies with staff and corrects the payroll records directly. One specified a small employer. Both downstream raters matched the first description to GDPval, a broad professional-work benchmark. Both matched the second to APEX Accounting. They called all four matches partial.

After seeing this result, we scored each description against both benchmarks while keeping its own duration, review time and other inputs fixed.

| Benchmark used | Direct correction, first description | Direct correction, second description |
|---|---:|---:|
| GDPval | 34.4% | 35.0% |
| APEX Accounting | 0% | 0% |

The choice of benchmark accounts for almost the entire 34-point gap. Each pair of raters agreed internally, so a rule that checked only for rater disagreement would have missed it. The pilot provides no ground truth for choosing between those benchmarks. [Calculations for both benchmarks](payroll_benchmark_check.csv)

The other two payroll definitions described a genuine alternative in which someone else enters the change. Michigan documents both assignments within the same institution. In departments where the timekeeper enters data, the timekeeper enters recent corrections directly and sends older ones to central payroll. The age of the correction determines who does the work. Neither first-pass run identified that condition. [University of Michigan payroll instructions](https://finance.umich.edu/finops/payroll/timekeeping/lateorcorrectedtimereports)

## Help desks show why the share of hours matters

Both first-pass runs proposed phone support and written tickets. The first run’s descriptions yielded 16.9% savings by phone and 1.7% in writing. If phone support occupies 25%, 50% or 75% of the worker’s hours on this duty, the estimated savings are 5.5%, 9.3% or 13.1%. The second run’s descriptions yielded 14.5% by phone and 5.8% in writing. The existing definition already includes both modes and assigns 60% of the time to live support.

In FY2024, 10.93% of support requests arrived by phone at the University of Colorado’s UIS service desk, compared with 68.17% at Louisiana State University’s service desk. Those figures establish variation in how requests arrive. To turn them into model weights we would need the time staff spend working live and in writing, including tickets that switch channels. [Colorado UIS impact report, p. 13](https://www.cu.edu/doc/impact-report-2024-accessiblepdf) · [LSU IT annual report, p. 6](https://upload.lsu.edu/its/files/its_ar_fy24.pdf)

The direction of the predicted savings depends on the downstream procedure. The archived analysis put live work at 28.9% and written work at 43.6%. On the same descriptions, the new raters put live work at 11.8% and written work at 4.3%. The archived analysis matched written support to GDPval, while both new raters chose WorkArena++. Under the project’s second headline assumption, which halves predicted success for benchmarks graded by tests or system state, all four new definitions yielded zero. This pilot therefore supports varying the channel mix while leaving open which channel saves more time.

## QA and invoices

For QA, one description ended when the analyst reported the findings to support. The two raters agreed that the median investigation took 60 minutes and that reviewing it took 25 minutes. One chose a software-testing benchmark and predicted 11.7% savings. The other chose GDPval and predicted 38.6%. Across all four definitions, forcing the same archived benchmark narrowed the range of average savings to 0.5–4.5%. Chevin’s support agreement documents two possible outputs, a workaround for support and a defect report for development. It does not establish who performs the investigation at other firms. [Chevin service agreement, p. 7](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-13/documents/706823/493687467984356-service-definition-document-2024-09-25-1420.pdf)

For invoices, the alternatives included posting invoices, preparing a payment batch and releasing authorized payments. The raters’ median work times ranged from 30 to 75 minutes across these versions. All chose APEX Accounting, and the model predicted zero net savings for all four. Some descriptions left the number of invoices unspecified. A future elicitation should specify the batch size or ask for a per-invoice estimate. UConn documents one of the proposed handoffs explicitly. Accounts Payable approves invoices and Cash Operations disburses the payments. [UConn disbursement procedure](https://bursar.uconn.edu/departments/cash-operations/accounts-payable-disbursements/)

## What I would change

I would ask the first-pass coder for distinct ways the duty is performed and **what determines which one applies**. I would give the downstream raters two independently worded descriptions of the same workflow, holding the actor, deliverable, case size and handoff fixed. If changing the wording switches the benchmark and materially changes the estimate, report the values under both plausible matches and investigate which one tests the actions the worker actually performs.

Once the estimate for each version is stable enough to use, combine versions using shares of unassisted working hours. With only a few versions, a weighted average is exact and requires no random sampling. Where the weights are unknown, show the result across plausible weights. Repeated LLM suggestions can help find versions, but their frequencies provide no evidence of how often workers do them.

## Design, files and cost

- We chose four duties in different occupations before elicitation. Two separate GPT-6.1-terra requests each saw only the original O*NET duties and occupations. Each proposed two definitions per duty. We kept all 16, including near-duplicates, and added the four archived definitions as controls. The sample was deliberately small and selected to surface ambiguity.
- Two independently shuffled downstream passes used the same model. Raters saw the occupation, duty, setting, work boundaries and reviewer. They could choose from all 44 existing benchmark IDs, each with a shortened description and no model performance information. Each pass rated all 20 definitions, eliciting active work duration, review time, domain, context and two benchmark matches. We scored each rating separately using the existing model and November 10, 2026 horizon estimates. This differs from the archived multi-model rating protocol. Changes from the archive include all downstream protocol differences.
- The 240 mixtures cover every pair of proposed definitions at 0%, 25%, 50%, 75% and 100% of duty hours under each of two model assumptions. Combinations illustrate sensitivity. The experiment did not estimate the frequency of any definition, and coders shared a model family, so both could omit the same work.
- The 12 completed API calls recorded **$0.076296** in token costs. One request lost its connection before returning usage. Including its maximum possible charge gives **$0.086012** for the pilot.

The [workflow scores](workflow_scores.csv) include both hours saved and the share of hours for which attempting delegation pays. The [component ratings and benchmark reasons](component_scores.csv), [workplace mixtures](workplace_mixes.csv) and [analysis script](study.py) are available alongside the saved prompts and model responses. Running `python3 study.py score` from this directory rebuilds the results from the saved responses without making API calls.
