# Outside data for validating the delegable share: what is actually downloadable

Research date: 16 Nov 2026. "Confirmed" means I fetched the file listing, README/schema, or the first rows myself in this session. "Not confirmed" means I saw only a page describing the data, or the page refused the request. Claims I could not verify are marked *(uncertain)*.

Abbreviations: AEI = Anthropic Economic Index; IWA = O\*NET Intermediate Work Activity (332 in total); DWA = Detailed Work Activity; GWA = Generalized Work Activity.

## Summary table

| # | Source | Data URL (status) | Unit, count | Key fields | Activity dates | Who produced the variables | Published | Licence |
|---|---|---|---|---|---|---|---|---|
| 1a | AEI v1 | hf.co/datasets/Anthropic/EconomicIndex `release_2025_02_10/` (confirmed) | O\*NET task name (lower-cased text, no ID). 3,514 rows. Collaboration split only at aggregate level | `onet_task_mappings.csv`: `task_name, pct`. `automation_vs_augmentation.csv`: `interaction_type, pct` | Dec 2024 to Jan 2025, Claude.ai | Claude (Clio) classifying conversations | 10 Feb 2025 | Data CC-BY, code MIT |
| 1b | AEI v2 | `release_2025_03_27/` (confirmed) | Task name. 3,364 rows in the by-task file, of which 2,298 are not 100% filtered | `automation_vs_augmentation_by_task.csv`: `task_name, feedback_loop, directive, task_iteration, validation, learning, filtered`. Also `task_pct_v2.csv`, `task_thinking_fractions.csv`, and `cluster_level_data/cluster_level_dataset.tsv` (`onet_task`, `collaboration:*_ratio`, `percent_records`, `percent_users`, bucketed) | Feb to Mar 2025, Claude.ai | Claude classifier | 27 Mar 2025 | CC-BY |
| 1c | AEI v3 | `release_2025_09_15/` (confirmed) | Long format: geography × facet × `cluster_name`, where the cluster can be an O\*NET task | `geo_id, geography, date_start, date_end, platform_and_product, facet, level, variable, cluster_name, value`. Task-level: `onet_task_pct`, `onet_task_collaboration_pct`. API file adds `onet_task::cost`, `::prompt_tokens` and `::completion_tokens` as indices | 4 to 11 Aug 2025. Claude.ai and 1P API, 1M each | Claude Sonnet 4 classifier | 15 Sep 2025 | CC-BY |
| 1d | AEI v4 ("economic primitives") | `release_2026_01_15/data/intermediate/aei_raw_{claude_ai,1p_api}_2025-11-13_to_2025-11-20.csv` (confirmed; files are 94 MB and 41 MB, so I read only the schema and first rows) | Same long format | Adds facets `task_success`, `human_only_ability`, `use_case`, `multitasking`, `human_only_time`, `human_with_ai_time`, `ai_autonomy`, `human_education_years`, `ai_education_years`, each crossed with `onet_task` (mean, median, sd, CI, count) | 13 to 20 Nov 2025. Claude.ai about 1M, API about 1M | Claude classifier. Prompts are in `aei_v4_appendix.pdf` | 15 Jan 2026 | CC-BY |
| 1e | AEI v5 ("learning curves") | `release_2026_03_24/data/aei_raw_*_2026-02-05_to_2026-02-12.csv` (confirmed) | Same schema as v4 | Same as v4. The cost index is no longer listed in the documentation | 5 to 12 Feb 2026 | Claude classifier | 24 Mar 2026 | CC-BY |
| 1f | AEI v6 ("Cadences") | `release_2026_06_26/data/aei_{claude_ai,1p_api}_2026-06-26.csv` (confirmed) | New schema with an O\*NET hierarchy: task (level 0), DWA (1), IWA (2), GWA (3); also SOC occupation and request topic. Monthly | `date_start, date_end, geo_id, geo_level, category_name, hierarchy_level, metric_id, value, node_name, node_external_id` (the O\*NET task ID or element ID). Metrics include `collaboration_bucket_automation_pct` and others listed in note 1f | Calendar months April and May 2026 | Claude classifiers. Values rounded to 2 decimals | 26 Jun 2026 | CC-BY |
| 1g | AEI "labor market impacts" | `labor_market_impacts/` (confirmed) | `task_penetration.csv`: 17,998 task rows, 1,354 non-zero. `job_exposure.csv`: 756 SOC codes | `task, penetration`; `occ_code, title, observed_exposure` | Built from Aug 2025 and Nov 2025 AEI usage | Derived from AEI and Eloundou β | 5 Mar 2026 | CC-BY |
| 1h | AEI robot exposure | `robot_exposure/` (confirmed) | 18,796 task rows; 923 occupations | `time_share` (Claude's estimate), `physical`, `exposure_tier` | 2026 | Claude Opus 5 with web search | 30 Sep 2026 | CC BY 4.0 |
| 2 | WORKBank (Shao et al., Stanford) | hf.co/datasets/SALT-NLP/WORKBank (confirmed); github.com/SALT-NLP/workbank (confirmed) | 844 tasks (worker file) or 846 (expert file), 104 occupations. Workers: 1,361 IDs in the desire file and 1,500 in the metadata. 53 expert IDs | Worker ratings: `Automation Desire Rating`, `Time`, `Human Agency Scale Rating`, `Reasons for Human Agency - Quality Oversight`, and others. Expert ratings: `Automation Capacity Rating`, `Human Agency Scale Rating`, and four task features | Jan to May 2025 | Humans (workers and AI experts) | arXiv Jun 2025; HF files 10 to 15 Jul 2025 | CC BY 4.0 (codebook) |
| 3a | Microsoft "Working with AI" (Tomlinson et al.) | github.com/microsoft/working-with-ai (confirmed) | 332 IWAs; 785 SOC codes | `iwa_metrics.csv`: `share_user, share_ai, completion_*, impact_scope_*, feedback_positive_fraction_*`. SOC files: `coverage_*`, `ai_applicability_score` | 1 Jan to 30 Sep 2024, US Bing Copilot | LLM classifiers, plus users' thumbs up/down | v1.1 (NeurIPS 2026 version) | CC BY 4.0 |
| 3b | OpenAI Signals v3.0 | Data dictionary PDF at cdn.openai.com/signals/data-dictionary.pdf (confirmed). Download page openai.com/signals/data-download (not confirmed: HTTP 403) | 24 CSVs. One is IWA × country × quarter (about 165 named IWAs plus "Other IWA") | `share_of_work_related_messages_by_onet_iwa_country_quarter.csv`: `country, quarter, iwa_cleaned, share_of_messages`. `ask_do_express` is given only by month, work-related flag and country, not by IWA | 1M consumer messages per month, Jul 2024 to Sep 2026 | LLM classifiers, with differential privacy (ε = 1) | 26 Oct 2026 (per secondary sources) | CC BY 4.0 |
| 3c | Census BTOS AI supplement | census.gov/hfp/btos/data (not confirmed) | Firm; tabulated by sector, state and size. 15 business functions | Whether the firm used AI in each function; worker task use; employment change | From 17 Nov 2025 (supplement) | Firm self-report | Story 26 May 2026; working paper CES-WP-26-25 | Public domain (US government) *(uncertain)* |
| 3d | Anthropic Claude Code expertise study | No data release (the report page was confirmed) | 400k sessions; 23 SOC major groups | Planning versus execution decision shares, success | Oct 2025 to Apr 2026 | Claude classifier | 16 Jun 2026 | n/a |
| 3e | SWE-chat | hf.co/datasets/SALT-NLP/SWE-chat (confirmed) | 17,968 real coding-agent sessions; 707 repos | Human-authored versus agent-authored code attribution, commits | Not checked | Logs | Updated 3 Oct 2026 | ODC-BY |
| 4a | O\*NET Task Ratings | `Task Ratings.txt` in the O\*NET database (dictionary confirmed for 30.0; 31.0 is the current release) | Task × scale; about 161.6k rows | Scale `FT` (Frequency of Task, categories 1 to 7, with `Data Value` = percent of respondents in each category), `IM` (importance), `RT` (relevance); also `N`, `Standard Error`, `Date`, `Domain Source` | Rolling incumbent surveys | Human job incumbents | Annual | CC BY 4.0 *(uncertain)* |
| 4b | O\*NET Work Context | `Work Context.txt` (dictionary confirmed) | Occupation × element | 4.C.3.a.1 Consequence of Error; 4.C.3.a.2.a Impact of Decisions on Co-workers or Company Results; 4.C.3.a.4 Freedom to Make Decisions; 4.C.3.b.2 Degree of Automation; 4.C.3.b.4 Importance of Being Exact or Accurate; 4.C.3.b.7 Importance of Repeating Same Tasks; 4.C.3.b.8 Determine Tasks, Priorities and Goals (IDs confirmed in the 30.0 Content Model Reference) | Rolling | Incumbents | Annual | as above |
| 4c | JOSSE (JIRA effort data) | zenodo.org/records/7022735 (page confirmed; I did not download the 193 MB zip) | Software issues from Apache, JBoss and Spring | Actual effort for every issue; expert estimates for 19% | Historical | Logs and developers | Aug 2022 | CC BY 4.0 |
| 4d | Hatgis-Kessell et al., "Estimating time spent on work tasks" | arXiv 2608.05172 (abstract confirmed; no data link found) | About 18,000 tasks | Time shares = O\*NET frequency × LLM-elicited time per instance; validated with worker data | n/a | LLM pairwise comparisons plus human validation | 2026 | unknown |

---

## Notes per source

### 1. Anthropic Economic Index (AEI)

**Releases.** The Hugging Face repository has eight folders: six numbered releases plus `labor_market_impacts` and `robot_exposure`. The data are CC-BY and the code is MIT, although the README's YAML tag says "mit". I found no Economic Index data release after 26 Jun 2026 other than the robot-exposure folder. The Anthropic Economics team page lists posts up to 5 Nov 2026, and none of them is a new AEI data release.

The April 2025 software-development report (Claude Code 79% automation versus Claude.ai 49%, data from 6 to 13 Apr 2025) released no data. The India Country Brief (16 Feb 2026) also released no file. It is based on v4, with 58,098 Indian conversations, and reports that 45.2% of India's O\*NET-mapped tasks are software-related.

**Unit of observation.**
- In v1 and v2 the unit is the O\*NET task statement, identified by lower-cased text with no task ID, so joining to O\*NET needs text matching.
- In v3 to v5 the unit is still the task statement, but it sits in the `cluster_name` field of a long-format file.
- In v6 the unit is the task with its numeric O\*NET Task ID in `node_external_id`, and the release also aggregates up the DWA, IWA and GWA levels and to SOC occupations.
- The reports do not give exact task counts beyond Claude.ai showing "over 3,000 unique work tasks" (v4). I did not count tasks in the large v3 to v6 files because I did not download them.

**Automation and augmentation.** Each conversation is placed in one of five collaboration patterns. "Automation" is directive plus feedback loop; "augmentation" is task iteration, learning and validation. There is also "none", and "filtered/not_classified".
- Task-level shares exist in v2 (`automation_vs_augmentation_by_task.csv`).
- In v3 to v5 they are in the `onet_task::collaboration` facet, as `onet_task_collaboration_pct` with cluster names like "task::directive".
- In v6 they are the metrics `collaboration_bucket_automation_pct`, `collaboration_bucket_augmentation_pct` and `collaboration_{directive,feedback_loop,task_iteration,learning,validation,none}_pct`, all per O\*NET node.

**Consumer versus business traffic.** Separate files exist for Claude.ai (consumer: Free/Pro, and later Max and Cowork) and for the first-party (1P) API, from v3 (Aug 2025) onward. The API files have no geography.

Claude Code coverage changes between releases:
- In v5 the API sample includes Claude Code, according to the March 2026 report.
- In v6 the 1P API file explicitly excludes Claude Code (`data_documentation.md`), and Claude Code data are not in the public files.
- Third-party clouds such as Bedrock and Vertex are excluded throughout.

Reported automation shares are as follows:
- Claude.ai: 45% automated in Nov 2025, down from 49% in Aug 2025.
- API: 77% automation in Aug 2025; "about three-quarters" in Nov 2025, with a 64% directive share; the March 2026 report says API automation then "decreased sharply", with no number given in the text.

**Task-level time, success and autonomy.** These exist in v4 and v5 per O\*NET task, as `onet_task_human_only_time_mean`/`_median`/CIs, `onet_task_human_with_ai_time_*`, `onet_task_ai_autonomy_*` (1 to 5 scale) and `onet_task_task_success_pct`.

v6 is different in three ways:
- It keeps `human_only_time_mean` (in hours) and `human_with_ai_time_mean` (in minutes; note that the units differ) and `ai_autonomy_mean`.
- It does not list any task-success metric. The word "success" does not appear in its documentation.
- It adds 32 `artifact_*_pct` output types.

**How these variables are produced.** Every content variable (task mapping, collaboration pattern, time, success, autonomy, education, use case, artifact) comes from Claude classifying the conversation. The v4 appendix gives the prompts.

The human-only time prompt asks how many hours "a competent professional would need to complete the tasks done by the Assistant". So it measures the work in that one conversation, not a full instance of the O\*NET task. Task success is Claude's own judgement of "did the Assistant complete the task". Only usage counts and API cost/token indices come from logs.

**Validation, including the claim you half-remembered.** You recalled a validation of Claude's time estimates against real software task times that found the estimates squeezed toward the middle. **We found that this is correct.** It is in "Estimating AI productivity gains from Claude conversations" (anthropic.com/research/estimating-productivity-gains, dated 25 Nov 2025), not in an AEI data release.

The test set was 1,000 JIRA tasks from the JOSSE dataset (Zenodo 7022735). Claude saw only each ticket's title and description, while developers had full codebase context. Correlations with actual completion time were:

| Estimator | Spearman ρ | Pearson r on logs |
|---|---|---|
| Human developers | 0.50 | 0.67 |
| Sonnet 4.5, zero-shot | 0.44 | 0.46 |
| Sonnet 4.5, with 10 calibration examples | 0.39 | 0.48 |

The article says Claude's estimates are "much more compressed" than the developers' estimates. Claude overestimates short tasks and underestimates long ones, and overall it tends to overestimate. No regression slope is reported. Self-consistency across prompt variants was r = 0.89 to 0.93 on logs, from 1,800 conversations per variant.

The other validations are weaker:
- Task success was checked against human researchers' ratings on a small set of transcripts where users had given feedback. No accuracy figure is published.
- Education years were compared to worker education only graphically.
- For collaboration mode, I found only robustness checks, such as re-running with Sonnet 3.7. I found no accuracy validation.

**Labor market impacts folder.** `observed_exposure` combines Eloundou β with AEI usage. A task counts as covered when it is feasible and has enough work-related use. Automated use gets full weight and augmented use gets half weight, and tasks are weighted by time share. The data come from the Aug and Nov 2025 AEI windows.

The article does not define `penetration` in `task_penetration.csv`. The values are continuous between 0 and 1, and 204 tasks equal exactly 1, so the definition is uncertain. The file has 17,998 rows with 17,992 unique task texts and no IDs.

**Robot exposure.** This is not about AI delegation. It is useful only because it gives `time_share` per task (a Claude estimate, summing to 1 within each occupation) for all 18,796 task rows. It is an LLM time weight, not a human one.

**Limitations for our purpose.**
- It measures use on one vendor's platforms, not firm-level delegation.
- Consumer and API mixes shift with products, for example coding moving into Claude Code and out of the public files.
- "Automation" means the shape of the conversation (a directive), not that a job was removed.
- All the features are coded by Claude, so their errors are likely correlated with our own LLM-coded features. That makes the AEI unsuitable as an "independent instrument" for the features, although it is fine as an outcome.
- Each release covers only a one-week window, except v6 which is monthly. Definitions change across releases: v2 to v3 changed the classifier model, and v5 moved to 2019 SOC codes.
- Rare tasks are suppressed or classed "not_classified".

### 2. WORKBank (Shao, Zope, Jiang, Pei, Nguyen, Brynjolfsson, Yang; arXiv 2506.06576)

The data are public on Hugging Face (`SALT-NLP/WORKBank`, created 10 Jul 2025, last modified 15 Jul 2025, not gated). The codebook (`codebook.pdf` on GitHub) states the licence is CC BY 4.0. Ratings were collected Jan to May 2025.

The files are:
- `worker_data/domain_worker_desires.csv`: 5,731 rows, which are worker-by-task ratings. There are 844 tasks, 104 occupations and 1,361 worker IDs, with 3 to 11 workers per task (median 7). The columns include:
  - `Automation Desire Rating`: answers to "If an AI system can do this task for you completely, how much do you want an AI to do it for you?", on a 1 to 5 scale.
  - `Time`: the worker's self-reported share of working time on the task, from 1 = 10% to 5 = 100%.
  - `Core Skill Rating`, `Job Security Rating` and `Enjoyment Rating`.
  - `Physical Action Requirement`, `Interpersonal Communication Requirement`, `Involved Uncertainty` and `Domain Expertise Requirement`, each on a 1 to 5 scale.
  - `Human Agency Scale Rating`, from 1 ("No Collaboration Needed") to 5 ("Essential Collaboration Needed").
  - Boolean reasons, including `Reasons for Human Agency - Quality Oversight` ("needs validation or oversight to ensure quality") and `- Control`, `- Domain Knowledge` and others.
  - `Self-reported Expertise`.
- `worker_data/domain_worker_metadata.csv`: 1,500 workers, with demographics and LLM-use frequency by type.
- `expert_ratings/expert_rated_technological_capability.csv`: 2,057 rows covering 846 tasks and 53 expert IDs, with 1 to 6 experts per task (median 2). The columns are `Automation Capacity Rating` (answers to "To what extent do current AI systems support automating this task?", 1 to 5, mean 3.40), the same four task features, and `Human Agency Scale Rating`.
- `task_data/task_statement_with_metadata.csv`: 2,131 tasks in 287 occupations. It has O\*NET `Task ID`, `Frequency`, `Importance`, `Relevance`, wage, employment and GWA. This is the candidate pool, larger than the set that was rated.

The main limitations are:
- Only 844 tasks and 104 occupations are covered, chosen to be computer-relevant.
- Expert ratings are thin, with a median of 2 per task.
- It records stated desire and capability, not observed delegation.
- The worker `Time` scale is coarse.

### 3. Other usage and adoption data

**Microsoft "Working with AI" (Tomlinson, Jaffe, Wang, Counts, Suri).** The repository is confirmed and licensed CC BY 4.0. The data are at the IWA level (332 rows, confirmed) and the SOC level (785 rows), from US Bing Copilot conversations dated 1 Jan to 30 Sep 2024. The paper's figure of about 200k conversations comes from secondary sources and is unconfirmed.

Each IWA has two sides: the user's goal and the AI's action. "AI action" is the closest Microsoft gets to a "doing" or delegation signal. The completion and impact-scope fields are LLM-classified; `feedback_positive_fraction_*` comes from users' thumbs reactions. There is no task-statement level, and the activity predates agents.

The 2026 follow-up, "AI in the Enterprise: How People Use M365 Copilot Chat" (arXiv 2605.23958, May 2026), covers 5.5M sessions mapped to O\*NET work activities. No data release is linked.

**OpenAI.** "How People Use ChatGPT" (Chatterji et al., 2025) introduced the asking/doing/expressing split. **OpenAI Signals v3.0** is public, under CC BY 4.0, and I confirmed this from the data dictionary PDF. Its IWA table gives `P(iwa_cleaned | country, quarter, work_related = 1)` for roughly 165 named IWAs, with an "Other IWA" bucket and a floor of 1,000 effective messages. Within-country shares are by quarter, from Q1 2025 to Q3 2026.

This source has important gaps for our purpose:
- It excludes enterprise accounts and Codex.
- There is **no "doing" share by IWA**: `ask_do_express` is crossed only with month, country and work-related.
- Everything is LLM-classified and protected with differential privacy noise.

I could not open the download page (HTTP 403) or the "Work at the Frontier" pages. The 26 Oct 2026 release date comes from secondary sources only.

**Anthropic, other 2026 work.** None of these released task-level data:
- Claude Code expertise study (16 Jun 2026): 400k sessions from Oct 2025 to Apr 2026. Users make about 70% of planning decisions and about 20% of execution decisions. Occupations are mapped only to SOC major groups.
- AEI Survey: launched 22 Apr 2026, with no microdata release stated.
- "AI expectations gap" (16 Oct 2026): a Morning Consult survey with n = 10,980. It asked who would do five tasks (AI alone, AI with a worker checking, worker with AI, or worker alone) and the share of a person's hours AI could do by 2030. No dataset is linked.

**Perplexity Comet agents** (Yang et al., arXiv 2512.07828, Dec 2025). This covers agentic queries mapped to O\*NET occupation clusters, with 90 tasks. I found no data release *(uncertain)*.

**SWE-chat** (SALT-NLP, COLM 2026). This has real Claude Code, Codex and Gemini CLI sessions, with attribution of code to the human or the agent. It is software-only and has no O\*NET mapping. It could serve as ground truth for software tasks.

**Census BTOS.** The second AI supplement, starting 17 Nov 2025, asks about AI use in 15 business functions (including IT, customer service, finance, HR, marketing, and R&D) and about workers' AI use for job tasks. The working paper (Bonney et al., CES-WP-26-25) reports these figures:
- 18% of firms used AI in a business function (32% employment-weighted).
- About 23% of firms have workers using AI for tasks (41% employment-weighted).
- AI-related employment decreases occur in about 2% of firms.

The public tables are by sector, state and size. There is no occupation breakdown, and I did not confirm the data URL. The task categories (writing, document analysis, search) are coarse.

**India IT/BPO.** I found NASSCOM/KPMG and NASSCOM/EY reports with function-level adoption statements, but no downloadable dataset with occupation- or task-level shares. The AEI India brief is the only India-specific usage source, and it has no file.

### 4. Human ratings of time, frequency, checking and firm-specificity

- **O\*NET `Task Ratings.txt`.** Scale `FT` (Frequency of Task) has categories 1 to 7: yearly or less, more than yearly, more than monthly, more than weekly, daily, several times daily, hourly or more. `Data Value` is the percent of incumbents in each category. There are also `IM` (importance), `RT` (relevance), `N` and `Standard Error`. The ratings are by task statement, from incumbents. This is the best human-rated frequency measure.
- **O\*NET `Work Context.txt`.** This is at the occupation level, rated by incumbents. "Structured versus Unstructured Work" is not in 30.0; the nearest item is 4.C.3.b.8 "Determine Tasks, Priorities and Goals". No O\*NET item directly measures "how much work is checked by others".
- **O\*NET Education, Training and Experience.** Only the `RL` scale appeared on the page I fetched. On-the-job and on-site training scales, which could proxy firm-specificity, exist in my recollection but are *not confirmed*.
- **WORKBank.** It has a worker-rated `Time` share and the "Quality Oversight" reason. These are the only task-level human ratings related to checking that I found.
- **Human time per task.** I found no public human-measured hours per O\*NET task.
  - JOSSE gives actual effort for software issues, but not mapped to O\*NET.
  - Hatgis-Kessell et al. (2026) combine O\*NET frequency with LLM-elicited time and human validation; I found no data link.
  - GDPval (`openai/gdpval` on Hugging Face) has 220 public tasks across 44 occupations, but the public parquet has **no time column**. Its fields are `task_id, sector, occupation, prompt, reference_files…, rubric_*`.
- **Firm-specificity.** I found no human-rated dataset at the task level.

---

## (a) Best sources for testing the delegable share against observed delegation

1. **AEI v6, 1P API file, O\*NET task level**: `collaboration_bucket_automation_pct` at `category_name == "onet"` and `hierarchy_level == 0`, joined on `node_external_id` (the Task ID), together with `pct` for volume. Use API traffic, because API use is the closest to firm-side delegation. The two months available are Apr and May 2026. Remember that this file excludes Claude Code.
2. **AEI v3, v4 and v5 API and Claude.ai files** for the trend over time (Aug 2025, Nov 2025, Feb 2026). Use `onet_task_collaboration_pct` and sum the directive and feedback-loop rows, and use `onet_task_pct` for volume. Together with v6 this gives four time points. v4 and v5 also have `onet_task_ai_autonomy_mean` and `onet_task_task_success_pct`, but these are Claude-coded.
3. **AEI `labor_market_impacts/job_exposure.csv`** (`observed_exposure`, 756 SOC codes) as an occupation-level outcome. It is already time-weighted and automation-weighted, but it is built partly from Eloundou β, which we also use.
4. **Microsoft `iwa_metrics.csv`** (`share_ai`, `completion_ai`) and **OpenAI Signals** IWA shares by quarter. These give independent-vendor usage at the IWA level. They measure usage intensity, not delegation.
5. **Census BTOS AI supplement**: firm-reported AI use by business function. Use it as a coarse external check at function or sector level.

## (b) Best sources of independent human ratings

1. **WORKBank**: expert `Automation Capacity Rating` and `Human Agency Scale Rating`, and worker `Human Agency Scale Rating`, `Automation Desire Rating`, `Time`, and `Reasons for Human Agency - Quality Oversight`. This covers 844 tasks.
2. **O\*NET Task Ratings `FT`, `IM` and `RT`** from incumbents, for frequency and importance of every task.
3. **O\*NET Work Context** items 4.C.3.a.1, 4.C.3.a.2.a, 4.C.3.a.4, 4.C.3.b.4, 4.C.3.b.7 and 4.C.3.b.8, at the occupation level.
4. **JOSSE**, for actual versus estimated effort, but only on software tasks. Anthropic used it to show that Claude's time estimates are compressed.
