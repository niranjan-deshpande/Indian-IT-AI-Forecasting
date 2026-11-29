# Sources on review time vs production time (and AI-assistance time savings)

Compiled 16 Nov 2026. In the URL column, "confirmed" means I fetched the page and saw the figure quoted. "Not confirmed" means I saw the figure only in a search-engine summary or a secondary page, or the fetch failed. Treat those as leads, not facts.

## The short version

Only a few sources give a review rate and a production rate for the same kind of item from the same population. These are the most useful:

1. **Translation (Terribile 2023/24).** This is the best source. It uses measured CAT-tool logs covering 90 million words. Revision takes about 21–28% of translation time.
2. **EFA 2026 rate chart.** This is a survey of editing pace (pages per hour) and writing pace, run in the same survey for each genre.
3. **Tax return review.** A practitioner norm puts it at about 0.4 reviewer hours per preparer hour.

In software we have a review *rate* (Cisco, 300–500 LOC/hour, with a 5-minute minimum) and Google's reviewer hours per week. We have no matched authoring time. Most code-review "time" data (Google, AIDev, Gerrit studies) is **latency**, meaning elapsed time until approval. It is not reviewer effort. METR's March 2026 maintainer study recorded review minutes per agent PR but did not publish them.

## A. Review time vs production time

| # | Source | URL (status) | What is measured | Type | Sample | Work → occupation | Item-level data? | Date | LLM-recallable? |
|---|---|---|---|---|---|---|---|---|---|
| A1 | Terribile, "Is post-editing really faster than human translation?" *Translation Spaces* (author MS on arXiv 2312.12660) | https://arxiv.org/abs/2312.12660 (confirmed, PDF text read) | Words per hour (WPH) at the translation stage and the revision stage, for human translation (HT) and MT post-editing (PE) | **Measured**: WPH "automatically recorded" by the LSP's CAT tool. Excludes breaks, research and reading briefs. | 879 linguists, 11 language pairs, ~66M words HT + ~24M words PE, 2.5 years (TranslateMedia) | Translation and revision → Interpreters & Translators (27-3091) | Summary only. There are tables of means, IQRs and SDs. The job-level data are proprietary. | Dec 2023 (arXiv); journal 2024 | Low. The specific ranges are obscure. |
| A1a | Temizöz (2017), as cited in A1 | via A1 (confirmed only as a citation inside A1) | Post-edit 498 WPH vs revise 1,752 WPH (linguists). Subject-matter experts post-edited 546 WPH and revised 1,116 WPH. | Measured (experiment) | Small. A1 describes it as limited to a 587-word text. | Translation / technical revision | No | 2017 | Low |
| A2 | Editorial Freelancers Association, 2026 Rate Chart | https://www.the-efa.org/rates (confirmed) | Pace in pages per hour (250 words/page) for proofreading, copyediting, developmental editing, writing and translation, by genre | **Self-reported survey** | >1,100 members. The survey ran Nov 2025 to mid-Jan 2026 and covers 2025 work. Response counts vary by question. | Writing vs editing/proofreading → Writers & Authors, Editors, Proofreaders, Technical Writers | Summary ranges only | 2026 (survey ran Nov 2025–Jan 2026) | Medium. Older EFA charts are widely copied, but the 2026 numbers are new. |
| A3 | SmartBear / Cisco code review study ("Best Practices for Peer Code Review" white paper; web page) | https://smartbear.com/learn/code-review/best-practices-for-peer-code-review/ (confirmed). PDF copy: https://files-cdn.cnblogs.com/files/dangjian/BestPracticesForPeerCodeReview.pdf (confirmed, text read) | Inspection rate in LOC per hour, effectiveness vs review size and duration, minimum review time | **Measured** by tool logs (per the PDF), but published as guidance/norms | 2,500 reviews, 50 programmers, 3.2M LOC, 10 months at Cisco | Code review → Software Developers | Summary only. It is vendor material, not peer-reviewed. | c. 2006 (PDF undated; study widely dated 2006) | **High.** "200–400 LOC, under 500 LOC/hr, 60–90 min" is widely repeated. An LLM will likely recall it. |
| A4 | Sadowski et al., "Modern Code Review: A Case Study at Google," ICSE-SEIP | https://research.google/pubs/modern-code-review-a-case-study-at-google/ ; PDF https://storage.googleapis.com/gweb-research2023-media/pubtools/4476.pdf (confirmed, text read) | Reviewer hours per week (from tool telemetry), changes reviewed per week, change size, review latency | **Measured** (Critique interaction logs, sessions with ≤10-minute gaps, over 5 weeks) | Review logs for 9M changes; 12 interviews; 44 survey responses | Code review → Software Developers | No (summary statistics) | 2018 | **High.** "Median 24 lines, under 4 hours latency, about 3 hours a week" is well known. |
| A5 | METR, "Many SWE-bench-passing PRs would not be merged into main" | https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/ (confirmed) | Maintainers' merge decision on agent PRs. "Review Time" was a recorded field, but **no values are published.** | Measured (recorded per review) | 4 maintainers (2 scikit-learn, 1 Sphinx, 1 pytest), 296 AI PRs plus golden patches (~68% of golden patches merged) | Code review of AI output → Software Developers | Collected but not released. The page has no data statement. **Ask METR for it.** | Mar 2026 | Low (recent) |
| A6 | Li et al., "The Rise of AI Teammates in SE 3.0" (AIDev dataset) | https://arxiv.org/html/2507.15003v1 (confirmed) | Review turnaround (median hours from PR creation to close) for agent vs human PRs; acceptance rates | Measured, but this is **latency, not effort** | 456,535 agent PRs, 61,453 repos (AIDev-Pop subset: 7,122 PRs) | Code review of AI PRs | **Yes**, public: github.com/SAILResearch/AI_Teammates_in_SE3 | Jul 2025 (expanded to 932,791 PRs in arXiv 2602.09185, Feb 2026, not fetched) | Low–medium |
| A7 | Khojah et al., "Same Scrutiny, More Time: Eye Tracking Insights into Reviewing LLM-Labelled Code" (ASE 2026) | https://arxiv.org/html/2606.26505 (confirmed) | Fixation time on code regions labelled as LLM-written vs not (all code was actually human-written) | Measured (eye tracking, lab) | 32 practitioners from 20 organisations; four PRs of 77 ± 10 LoC; each review capped at 10 min | Code review → Software Developers | Not stated | Jun 2026 | Low |
| A8 | Mozannar et al., "Reading Between the Lines" (CHI 2024; arXiv 2210.14306) | https://www.erichorvitz.com/Reading_between_the_lines_CHI_2024.pdf (confirmed, text read) | Share of session time spent "verifying suggestion" while coding with Copilot | Measured video, **self-labelled** retrospectively | 21 programmers, 3,137 labelled segments; mean task 12.23 min (SD 3.98) | Verifying AI output inline → Software Developers | Possibly (labelled sessions; release not checked) | 2022 arXiv / May 2024 CHI | Medium |
| A9 | Mendlowitz, "19 Ways to Make Reviewers Happier," CPA Trendlines | https://cpatrendlines.com/2020/11/23/19-ways-to-make-reviewers-happier/ (confirmed; partly paywalled) | Tax return review hours per preparer hour | **Practitioner norm** from conversations with firms | Unstated | Tax return review → Tax Preparers / Accountants | No | Nov 2020 | Low |
| A10 | LawGeex NDA study, reported in ABA Journal | https://abajournal.com/news/article/ai_software_is_more_accurate_faster_than_attorneys_when_assessing_ndas (confirmed) | Minutes for lawyers to issue-spot 5 NDAs | Measured. Vendor-run study. | 20 US-trained lawyers, 5 NDAs | Contract review → Lawyers | No | Feb 2018 | **High.** "92 min vs 26 s" is very well known. |
| A11 | Chavis, "Hitting the Mark on Coder Performance," *For The Record* | https://www.fortherecordmag.com/archives/0219p22.shtml (confirmed) | Inpatient coding rate (charts per hour). **No auditor rate.** | Measured (vendor himagine production data) | 882,766 inpatient cases, Jan 2017–Apr 2018 | Medical coding → Medical Records Specialists | No | Feb 2019 | Low |
| A12 | Call Centre Helper, "Quality Assurance Staff to Agent Ratio" | https://www.callcentrehelper.com/quality-assurance-staff-to-agent-ratio-206976.htm (confirmed) | Evaluations per agent per month. No minutes per evaluation, and it says there is no industry QA-to-agent ratio. | Practitioner norm | n/a | Contact-centre QA → Customer Service Reps / QA evaluators | No | Apr 2022 (modified Jul 2026) | Medium |
| A13 | Verint, "QM Assessments: How Many is Enough?" | https://verint.com/blog/qm-assessments-how-many-is-enough (confirmed) | Calls reviewed per agent per month (consensus vs statistical need) | Norm / worked example | n/a | Contact-centre QA | No | Jul 2013 | Low |
| A14 | Randall Rice, tester-to-developer ratio survey | https://randallrice.blogspot.com/2010/01/tester-to-developer-ratio-initial.html (confirmed) | Developers per tester | Self-reported survey | 53 respondents | Software QA → Software QA Analysts & Testers | No | Jan 2010 | Medium. "1:3" folklore is common. |
| A15 | EASE summary of Publons 2018 Global State of Peer Review | https://ease.org.uk/2018/10/2018-global-state-of-peer-review-report-released/ (confirmed) | Days to complete a peer review (latency). The often-quoted "median 5 hours per review" was **not confirmed** (only in a search summary; the WUR blog fetch timed out). | Survey plus Publons data | ~11,000 researchers | Journal peer review → Postsecondary teachers / scientists | No | Oct 2018 | Medium |
| A16 | Double data entry: Reynolds-Haertle & McBride (1992, CAST trial); Barchard & Pace posters (UNLV) | https://pubmed.ncbi.nlm.nih.gov/10715507/ (fetch blocked). UNLV posters **not fetched** | Extra time for double entry vs single entry | Measured | Unknown | Data entry → Data Entry Keyers | No | 1992; 2008–09 | Low |
| A17 | Medical-coding auditor rates (AAPC forum threads) | https://aapc.com/discuss/threads/average-number-of-chart-notes-that-can-be-audited-per-day.42321 (confirmed, but **contains no number**) | Records audited per day | Forum, self-reported | n/a | Medical coding audit | No | 2010 | n/a |
| A18 | eDiscovery review rates (UnitedLex; Reveal vendor blog) | Not fetched | Documents per hour in first-level review (35–40 or 50–75 docs/hour per the search summaries) | Vendor norm | n/a | Legal document review → Paralegals / Lawyers | No | 2020s | Medium |

### Exact figures from each confirmed source

**A1 Terribile (translation).**
- The "most typical speed values" (p. ~24 of the MS) are:
  - Human translation (HT), translation stage: **330–820 WPH**.
  - HT, revision stage: **1,200–3,870 WPH**.
  - Post-editing (PE), translation stage: **530–1,440 WPH**.
  - PE, revision stage: **1,990–5,540 WPH**.
- PE translation was on average 66% faster than HT, and PE revision was 38% faster than HT revision. In English→Polish, PE was slower than HT in 89% of jobs.
- **Derived ratio (my calculation).** Revision time as a share of translation time is 330/1,200 = 0.28 at the slow end and 820/3,870 = 0.21 at the fast end. For PE it is 0.27 and 0.26. So **revision takes about 21–28% as long as producing the text**, consistently across HT and PE.
- Revision speed varies a lot between revisers. The IQR of revision speed across HT revisers is 2,026 WPH.
- The paper also cites earlier HT speeds. Toral, Wieling and Way (2018) found 503 WPH for HT and 685 WPH for NMT post-editing. The EU DGT reported HT averages of 450–720 WPH and PE averages of 410–910 WPH. A1 says no prior publication besides Temizöz had studied revision speed in HT, apart from a few ProZ forum threads.

**A1a Temizöz.** Linguists post-edited at 498 WPH and revised at 1,752 WPH, so revision time is about 0.28 of post-editing time. Subject-matter experts post-edited at 546 WPH and revised at 1,116 WPH, a ratio of about 0.49.

**A2 EFA 2026 pace chart (pages/hour, 250 words/page).**

| Genre | Proofreading | Copyediting | Developmental editing |
|---|---|---|---|
| Business/marketing | 9–12 | 5–10 | 5–10 |
| Legal | 12.5–15 | 8–10.5 | 3–6 |
| Medical | 6–10 | 4.5–9 | 3–5.5 |
| Technical | 5–10 | 5–10 | 3.5–6.5 |
| Nonfiction | 7–12 | 5–9 | 4–8 |

- Writing pace for business/marketing is 1.0–5.0 pages/hour for ghostwriting and 1.5–4.5 for work-for-hire.
- Translation pace is 1–2 pages/hour from English and 2–5 pages/hour into English.
- **Derived (my calculation).** Using midpoints for business writing, writing takes 3 pp/h (0.33 h/page) and proofreading takes 10.5 pp/h (0.095 h/page), so proofreading takes about **0.29 of writing time**. The full range runs from 0.08 to 0.56. Copyediting at 7.5 pp/h comes to about 0.40 of writing time.
- Caveat: proofreading and copyediting fix errors as well as check, so they are not pure accept/reject review.

**A3 Cisco/SmartBear.**
- Recommended inspection rate: "less than 300–500 LOC/hour". Effectiveness drops "severe[ly]" above 400–500 LOC/hour, and above 1,000 LOC/hour the reviewer "isn't actually looking".
- Review 200–400 LOC at a time, over at most 60–90 minutes, which should find 70–90% of defects.
- "Always spend at least five minutes reviewing code – even if it's just one line." This matches the project's "fixed few minutes per item" assumption.
- Lightweight reviews took on average 6.5 hours less than formal inspections. A formal inspection averages 9 hours per 200 LOC.
- No authoring time is given.

**A4 Google.**
- Developers spend an average of 3.2 hours a week reviewing (median 2.6), measured from tool telemetry.
- The median developer reviews 4 changes a week (80% review fewer than 10), and the median developer authors about 3 changes a week.
- The median change modifies 24 lines. Over 10% of changes modify one line, about 90% modify fewer than 10 files, and over 35% modify one file.
- The median reviewer count is 1.
- Median time to initial feedback is under an hour for small changes and about 5 hours for very large changes. Median overall review latency is under 4 hours, compared with 14.7–19.8 hours at the Microsoft projects in Rigby & Bird.
- **Derived (rough, my calculation).** 2.6 h × 60 / 4 changes ≈ 39 reviewer-minutes per change, for a median change of 24 lines. This mixes medians across different people, so it is an order-of-magnitude figure only.

**A5 METR.**
- The 296 AI PRs come from five models (Claude 3.5 Sonnet through Sonnet 4.5 and GPT-5).
- Golden patches change about 17 lines on average. The SWE-bench human time estimates are ranges, such as 15 min–1 h.
- Maintainers recorded "how long it took to review the PR", but the note gives no values.
- **This is the single most valuable dataset to request**, because it pairs review minutes, a task-time estimate and the accept/reject decision for each AI item.

**A6 AIDev.** Median turnaround in hours from creation to close (accepted / rejected), with acceptance rate:

| Author | Accepted (h) | Rejected (h) | Accepted % |
|---|---|---|---|
| Human | 3.9 | 27.6 | 76.8 |
| Codex | 0.3 | 2.4 | 65.3 |
| Devin | 2.2 | 93.9 | 48.9 |
| Copilot | 17.2 | 4.6 | 38.2 |
| Cursor | 2.4 | 1.1 | 51.4 |
| Claude Code | 6.9 | 1.8 | 52.5 |

These are elapsed times, not effort. Copilot agent "resolution" time (from PR creation until the agent finishes) is a median of 12.8 minutes. The text and the table disagree on some acceptance rates.

**A7 Khojah et al.** Participants fixated longer on code labelled as LLM-written, by up to about 15 s on regions that take over 20 s to review. On a 25-LoC region the increase was +15 s (≈60%). The log-scale label effect was 0.33 (95% CI 0.09 to 0.56). Review thoroughness did not change.

**A8 Mozannar et al.** "Verifying suggestion" was the largest state, taking **22.4%** of session time (SD 12.97). It was in the top three states for 14 of 21 participants. Participants accepted 34.0% of the 1,024 suggestions shown.

**A9 Tax returns.** A reader asked about a ratio of **0.75 review hours per preparer hour**. Mendlowitz replied: "You are high and most firms I speak with are also high with an average time of about 24 minutes, or .4, hour." So the practitioner norm is about **0.4 h of review per preparer hour**. One firm reported 0.75.

**A10 LawGeex.** 20 lawyers took an average of 92 minutes to assess all five NDAs, about 18 minutes per NDA. Lawyer accuracy averaged 85%, against 94% for the AI. No drafting time is given. This is first-pass review of a counterparty document, not a check of a colleague's work.

**A11 Medical coding.** Inpatient coders averaged 2.02 cases per hour overall. The rate was 2.11 at academic medical centres, 2.75 at community hospitals, 1.87 when length of stay exceeded 5 days, and 2.22 when it was 4 days or less. An interviewee gave examples of 3–4 charts per hour at a critical access hospital and 1.5 at a large academic trauma centre. The commonly accepted quality standard is 95%. I found **no confirmed auditor rate**. A search summary cited forum claims of "90 records per 8-hour day" and "2 hours per record to validate a DRG", both unconfirmed.

**A12/A13 Contact centres.**
- The most common practice is 3–5 evaluations per agent per month (A12). Verint (A13) cites a "consensus" of about 8, and computes that about 65 would be needed statistically for an agent handling 1,400 conversations a month.
- **Derived (my calculation).** 3–8 of 1,400 calls means about 0.2–0.6% of calls are reviewed.
- Neither source gives minutes per evaluation.

**A14 Testers.** The 53 respondents averaged **4.52 developers per tester**. The most common ratios were 3:1 (6 responses) and 2.5:1 (5). Responses ranged from 20:1 to 15 developers per 18 testers.

**A15 Peer review.** The median is 16.4 days to complete a review after agreeing (mean 19.1). Hours per review are unconfirmed.

**A16 Double data entry (not confirmed).** Search summaries say double entry raised data-entry time by 37% (CAST trial, 1992). The UNLV posters say double entry took about 31% longer than visual checking, which in turn took about 26% longer than single entry. If correct, visual checking adds about 0.26 of entry time. The PubMed fetch was blocked.

### Gaps and things I could not confirm
- **Microsoft code review.** A blog claims reviewers spend "6 min per file for small PRs, 1.5 min/file for large PRs". I found no original source, so it is unverified. The Microsoft figure in A4 (median 24 h to approval) is latency.
- **Audit and accounting.** I found no confirmed figure for workpaper review hours vs preparation hours, or for engagement-quality-review hours. PCAOB's proposed firm metrics include senior-vs-junior hours, but I did not obtain values. A Queensland Audit Office report has a "senior staff time 15–25%" benchmark, but the fetch failed. I did not research invoice-approval minutes.
- **Pharmacy verification.** It is a promising pair (technician fill vs pharmacist check), but I confirmed only the fill time. Technician fill time was 361 ± 199 s per prescription at one community pharmacy (JAPhA 2011, https://pmc.ncbi.nlm.nih.gov/articles/PMC3304454/, confirmed). I found no matched pharmacist verification time.
- **Transcription.** Vendor blogs give manual transcription at about 4:1 audio time with 15–30 min of proofreading per audio hour, which implies proofreading is about 6–12% of production time. None of these pages were fetched.
- **Spans of control.** These are not researched. They could be derived from BLS OEWS employment counts of "First-Line Supervisors of X" relative to X, as a cross-check.

## B. AI-assistance time-savings studies (2023–2026)

| Study | Domain | Design and sample | Effect | Date | URL (status) |
|---|---|---|---|---|---|
| Peng et al. | Software (write HTTP server in JS) | Lab RCT; n=95 per later citations (not on the abstract page) | 55.8% faster | Feb 2023 | https://arxiv.org/abs/2302.06590 (confirmed effect) |
| Cui, Demirer, Jaffe, Musolff, Peng, Salz | Software | 3 field RCTs (Microsoft, Accenture, F100); 4,867 developers | +26.08% (SE 10.3%) weekly completed tasks among users; larger for juniors | 2024 SSRN; *Management Science* 2025 | https://papers.ssrn.com/abstract=4945566 (not confirmed; search summary) |
| Paradis et al. (Google) | Software (enterprise task) | RCT; 96 Google engineers | About 21% less time, wide CI | Oct 2024; ICSE-SEIP 2025 | https://arxiv.org/abs/2410.12944 (not confirmed; search summary) |
| Becker et al. (METR) | Software (OSS maintainers' own issues) | RCT; 16 developers, 246 tasks | +19% completion time (slower) | Jul 2025 | https://arxiv.org/abs/2507.09089 (confirmed) |
| METR uplift update | Software | Late-2025 RCT; 57 developers, 800+ tasks | Returning developers −18% time (CI −38% to +9%); new recruits −4% (CI −15% to +9%). METR calls the estimate likely biased by selection. | Feb 2026 | https://metr.org/blog/2026-02-24-uplift-update/ (confirmed) |
| Brynjolfsson, Li, Raymond | Customer support | Staggered field rollout; 5,179 agents | +14% issues resolved per hour (34% for novices) | Apr 2023; QJE 2025 | https://www.nber.org/papers/w31161 (confirmed) |
| Dillon, Jaffe, Immorlica, Stanton | Office work (M365 Copilot) | Field RCT; 7,137 workers, 66 firms | Users spent about 2 fewer hours a week on email (the NBER version says 3.6 h, 31%) | Apr–May 2025 | https://arxiv.org/abs/2504.11436 (not confirmed; search summary; versions differ) |
| Noy & Zhang | Writing (professional writing tasks) | Online RCT; 444 professionals (working paper; the *Science* version may differ) | −10 min (37%) on a 27-min task; time −0.8 SD; quality +0.4 SD | Mar 2023 WP; *Science* Jul 2023 | https://economics.mit.edu/sites/default/files/inline-files/Noy_Zhang_1.pdf (confirmed, WP text) |
| Dell'Acqua et al. (BCG) | Consulting / writing / analysis | Pre-registered RCT; 758 consultants | Inside the frontier: 12.2% more tasks, 25.1% faster, higher quality. Outside it, 19 points less likely to be correct. | Sep 2023; *Org Science* 2026 | https://papers.ssrn.com/abstract=4573321 (not confirmed; search summary) |
| Choi, Monahan, Schwarcz | Legal writing | RCT; 60 law students, 4 tasks, GPT-4 | Large, consistent speed gains; slight and inconsistent quality gains | 2024 (*Minn. L. Rev.*) | https://papers.ssrn.com/abstract=4626276 (not confirmed) |
| Schwarcz et al., "AI-Powered Lawyering" | Legal | RCT; upper-level law students, 6 tasks, Vincent AI and o1-preview | Vincent: productivity gains of ~38–115% on 5 of 6 tasks | 2025 | https://www.law.berkeley.edu/wp-content/uploads/archive/2025/12/AI-Powered-Lawyering.pdf (not confirmed) |

## Ranked shortlist for coder validation (part A)

Each entry gives the question to pose to a coder and the answer we know. The answers are only as good as the source type noted. Items 1–3 have a production rate and a review rate from the same source, so they test the ratio directly.

1. **Terribile (A1), translation revision.** This is measured log data at large scale and not memorable.
   - Q: "A professional translator produces a 2,000-word marketing/technical translation from scratch. How long does a second linguist need to revise it (ISO 17100-style, accept or correct)?"
   - Truth: translation takes 2.4–6.1 h (330–820 WPH). Revision takes 0.52–1.67 h (1,200–3,870 WPH). **The ratio is about 0.21–0.28.**
   - A variant for MT post-edited text: revising 2,000 words takes 0.36–1.0 h (1,990–5,540 WPH), against post-editing at 530–1,440 WPH.

2. **Tax return review (A9).** This is a practitioner norm and is obscure.
   - Q: "For an individual 1040 that took a preparer 1 hour, how many minutes does a reviewing CPA spend?"
   - Truth: about **24 minutes (0.4 h per preparer hour)** is the typical firm average. One firm reported 0.75.

3. **EFA 2026 (A2), proofreading and copyediting vs writing.** This is self-reported but has a large sample and is new.
   - Q: "A business/marketing writer produces 10 pages (2,500 words). How long does a proofreader take? A copyeditor?"
   - Truth: writing takes 2–10 h (1–5 pp/h). Proofreading takes 0.8–1.1 h (9–12 pp/h). Copyediting takes 1–2 h (5–10 pp/h).
   - Medical and technical variants are in the A2 table.

4. **Cisco/SmartBear (A3), code review rate and minimum.** This is a well-known norm, so use it as a recall control rather than a test item.
   - Q: "Minutes to properly review a 200-line change? A 1-line change?"
   - Truth: **24–40 min** at the recommended 300–500 LOC/h, and a **5-minute minimum** for a 1-line change.

5. **Google (A4), reviewer effort per change.** This is measured telemetry, but only a rough derived figure.
   - Q: "At a large tech firm with small changes (median 24 lines), how many reviewer hours a week does a developer spend, and how many changes do they review?"
   - Truth: a mean of 3.2 h and median of 2.6 h a week, with a median of 4 changes, so roughly **~40 min per change** (derived). The weekly-hours figure is the clean one to test.

6. **Translation revision vs post-editing, Temizöz (A1a).**
   - Q: "A linguist post-edits at about 500 WPH. How fast do they revise someone else's post-edited text?"
   - Truth: **1,752 WPH** (linguists) and 1,116 WPH (subject-matter experts).

7. **LawGeex (A10), contract review minutes.** This is well known, so use it as a recall control.
   - Q: "How long does an experienced lawyer take to issue-spot a standard NDA?"
   - Truth: **~18 min** (92 min for 5 NDAs; individual range reported as 51–156 min for the set in a search summary, not confirmed).

8. **Mozannar (A8), verification share inside AI-assisted coding.**
   - Q: "What share of a Copilot-assisted coding session goes to verifying suggestions?"
   - Truth: **22.4%** (SD 13).

9. **Contact-centre QA sampling (A12/A13).**
   - Q: "How many calls per agent per month does a typical QA team evaluate, and what share of calls is that?"
   - Truth: **3–5 is the most common** (8 by a vendor's consensus), which is about 0.2–0.6% of about 1,400 calls. Minutes per evaluation are unknown.

10. **Developers per tester (A14).** This is weak, self-reported and old, so use it only as a staffing-ratio sanity check.
    - Q: "Developers per dedicated tester?"
    - Truth: mean **4.5**, mode 3.

**Action item.** Ask METR (A5) for the per-PR review minutes from the March 2026 maintainer study. It would be the only source that directly pairs review minutes for AI-generated items with task size or time and an accept/reject decision. The public AIDev data (A6) can provide size-vs-latency pairs, but not effort.

**Validation/test split suggestion.** Put the less-recallable, measured sources (A1, A1a, A9, A2, A8) in the **test** set. Use the well-known ones (A3, A4, A10) as a **validation/recall-control** set, because a coder can answer them from memory rather than by reasoning.
