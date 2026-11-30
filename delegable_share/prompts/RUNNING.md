# Running the coders

## From 30 Nov 2026: API coders through `scripts/coder.py` (final paper)

All coding for the paper runs through the API, on OpenRouter (the project's $500 credit). The
Anthropic and OpenAI keys in `.env` are the user's own money; use them only if asked.
`scripts/coder.py` is the only way coders are called. It:

- logs every HTTP call, failed tries included, to `coding/api_ledger.jsonl`, and refuses a call
  that would take the project past **$400** or a run past the cap the caller sets;
- caches each valid answer in `coding/api_cache/<run>/` under a hash of model, messages and
  parameters, so a stopped run resumes without paying again, and any prompt or model change is a
  fresh call; `replicate=1, 2, ...` asks for an independent repeat (stability tests);
- parses the reply as JSON and re-samples (up to 3 tries) if it fails the caller's checks;
- writes run, prompt version, requested model, the model and provider that answered,
  parameters, tokens and cost into every output row;
- asks OpenRouter only for providers that support every parameter sent and do not keep prompts
  for training; refuses Fable and Astra models.

**One item per call** (fresh context each time), so the batch-order safeguards below are no
longer needed. Each coder's reasoning effort is set explicitly and recorded in the rows.
Tests: `python3 delegable_share/scripts/test_coder.py` (offline). Smoke test:
`scripts/coder_smoke.py` (3 validation items, a fraction of a cent).

Not yet supported: OpenRouter's half-price `:batch` variants (asynchronous `/api/v1/batches`).
Worth adding before the 2,000-statement run.

The rest of this file describes the subagent set-up used for all results up to 30 Nov 2026.

---

# Earlier set-up: coders as Claude subagents (not API calls)

Decision 2026-11-09: every coding stage runs as Claude Code subagents launched from a
session, which costs nothing extra under the enterprise plan, rather than as API calls.
This file describes how, and what that changes in the design.

## What changes

| Spec assumes (API) | With subagents | How we handle it |
|---|---|---|
| One call per statement, fresh context each time | One agent codes a **batch** in one context, so earlier items can anchor later ones | Batches of up to about 34 items (reasoning held up at that size). Each of the three coders gets the items in a **different random order**, so anchoring doesn't line up across coders. Stage 2/3 batches mix occupations. |
| Coders independent by construction | Agents can read the file system, including other coders' output | Brief each agent with only the prompt text and its inputs, embedded inline. Tell it to read nothing else and write only to its own directory. Launch the three coders at the same time. |
| Coders see only the prompt | Agents could open SPEC.md (model, parameter values, framing) | Same as above. The coders never see the spec, so knowing what the numbers feed can't bias them. |
| Temperature/seed fixed, exact model pinned | No control over temperature or seed; the model is whatever the session runs | Record model ID, date and batch ID in every output. Keep all raw outputs. Reproducibility means "same prompt, same model", not identical bytes. |
| Structured output enforced by the API | Agent writes JSON files by hand | `scripts/validate_stage1.py` and `stage2.py validate` check schema, shares sum to 1, p10 ≤ p50 ≤ p90, categories valid. Failed items get re-queued to a fresh agent. |
| Model knowledge only | Agents have web search | Forbidden in the brief for Stages 1–2 (they should describe work from general knowledge, consistently). Revisit later as a variant. |

## Models

- Stage 1: one Sonnet coder (Opus in the pilot) and GPT-6.1 Terra on the same brief; an Opus
  subagent settles the statements where they disagree. No reconcile round.
- Stages 2+3 (one pass) and benchmark item times: two Sonnet coders and Terra; numbers are the
  median of three, the match is the plurality, and Opus settles three-way splits.
- Never Fable.
- OpenAI: Terra or Sol only, never Astra. Every call goes through `scripts/openai_client.py`,
  which logs to `coding/openai_ledger.jsonl` and stops at an $80 project total. The key is in the
  repo-root `.env` (gitignored).

## Batching as run

| Stage | Unit of work |
|---|---|
| 1 Units | one brief per group of about 3 occupations (instructions once, one output file per occupation) |
| 1b Duplicates | one side-by-side pass per occupation |
| 2+3 Features and match | up to about 34 work items per agent, × 3 coders, each with its own random order and catalog order |
| Benchmark item times | 24 items per benchmark; batches of about 35 items per agent |

A subagent costs about 65–70k tokens before it reads anything, so fewer, larger batches are the
main way to save usage. Large fan-outs with the Workflow tool need the user's go-ahead each time.

## Files

```
prompts/stage1_unit_schema.md, stage1b_duplicates.md, stage1c_stages.md (draft, not yet used), stage23_combined.md, benchmark_times.md
                                    the coder instructions in use (stage2_features.md and
                                    stage3_match.md are the parts stage23_combined.md is built from)
coding/stage1/<run>/                per-occupation unit files; <run>_terra/ the GPT pass;
                                    <run>_final/ the reconciled units table
coding/stage2/<run>/                briefs/, s1/, s2/, t/ (raw coder output), features.csv,
                                    matches_final.csv, delegable/ (D and S)
coding/bench_times/<run>/           the same layout for benchmark item times
scripts/stage1_briefs.py, openai_stage1.py, validate_stage1.py, reconcile_stage1.py
scripts/stage1b_duplicates.py, reconcile_dupes.py
scripts/stage23.py, stage2.py       build briefs, validate, combine, adjudicate matches
scripts/bench_times.py              build, terra, score, collect (BT_PROMPT swaps the prompt file)
scripts/horizons.py, delegable.py, build_page.py
```

## Brief template (wraps each stage prompt)

```
You are a coder in a research pipeline. Follow the instructions below exactly.
Use only the information in this message: do not read any files, and do not
search the web. Code each item independently, in the order given. Do not
compare items or adjust earlier answers.

Write one JSON array to <output path>, one element per item, each element
being the output object described in the instructions plus "item_id". Write
nothing else. Then reply "done <n> items".

=== INSTRUCTIONS ===
<stage prompt, incl. worked examples>
=== ITEMS ===
<items>
```
