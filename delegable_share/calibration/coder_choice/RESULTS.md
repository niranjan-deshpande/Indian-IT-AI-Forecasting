# Coder-choice trial: results

Six API models on the 70-item validation sub-sample, prompt version E, one item per call. Measures and reading are fixed in `PLAN.md`. 'old' columns are the earlier subagent run of the same prompt on the same items (batched, Nov 2026). 'median' rows combine one model from each family.

## Level: estimate ÷ true time (median)

| Coder | Jira issues (30) | METR tasks (13) | SWE-bench Verified (8) | Terminal-Bench 2 (10) | Finance questions (9) | All | spread across sources |
|---|---|---|---|---|---|---|---|
| Sol 6.2 | ×0.26 | ×0.81 | ×2.49 | ×0.75 | ×1.40 | ×0.66 | ×2.32 |
| Terra 6.1 | ×0.49 | ×1.49 | ×4.74 | ×2.00 | ×1.75 | ×1.00 | ×2.25 |
| Sonnet 5.5 | ×0.27 | ×0.66 | ×2.00 | ×0.71 | ×1.60 | ×0.61 | ×2.21 |
| Haiku 5.5 | ×0.31 | ×0.91 | ×3.00 | ×0.94 | ×3.00 | ×0.71 | ×2.60 |
| DeepSeek 4.1F | ×0.30 | ×1.32 | ×2.63 | ×1.41 | ×2.25 | ×0.79 | ×2.35 |
| Hydrogen | ×0.31 | ×0.66 | ×2.33 | ×0.61 | ×1.50 | ×0.63 | ×2.22 |
| old Sonnet subagent | ×0.41 | ×0.83 | ×2.74 | ×1.08 | ×1.60 | ×0.82 | ×2.04 |
| old Terra (batched) | ×0.45 | ×1.98 | ×6.48 | ×2.45 | ×3.00 | ×1.50 | ×2.66 |
| median: Sol 6.2 + Sonnet 5.5 + DeepSeek 4.1F | ×0.30 | ×0.83 | ×2.42 | ×0.87 | ×1.60 | ×0.67 | ×2.22 |
| median: Sol 6.2 + Sonnet 5.5 + Hydrogen | ×0.30 | ×0.66 | ×2.42 | ×0.71 | ×1.50 | ×0.60 | ×2.25 |
| median: Sol 6.2 + Haiku 5.5 + DeepSeek 4.1F | ×0.30 | ×0.91 | ×2.83 | ×0.94 | ×2.25 | ×0.71 | ×2.44 |
| median: Sol 6.2 + Haiku 5.5 + Hydrogen | ×0.31 | ×0.66 | ×2.58 | ×0.75 | ×1.50 | ×0.66 | ×2.26 |
| median: Terra 6.1 + Sonnet 5.5 + DeepSeek 4.1F | ×0.31 | ×1.32 | ×3.16 | ×1.41 | ×1.75 | ×0.86 | ×2.36 |
| median: Terra 6.1 + Sonnet 5.5 + Hydrogen | ×0.32 | ×0.75 | ×2.50 | ×0.77 | ×1.60 | ×0.64 | ×2.19 |
| median: Terra 6.1 + Haiku 5.5 + DeepSeek 4.1F | ×0.31 | ×1.32 | ×3.46 | ×1.41 | ×2.40 | ×0.86 | ×2.49 |
| median: Terra 6.1 + Haiku 5.5 + Hydrogen | ×0.31 | ×0.91 | ×3.00 | ×0.94 | ×1.75 | ×0.75 | ×2.32 |

## Typical error (median absolute, factor)

| Coder | Jira issues (30) | METR tasks (13) | SWE-bench Verified (8) | Terminal-Bench 2 (10) | Finance questions (9) | All | mean over sources |
|---|---|---|---|---|---|---|---|
| Sol 6.2 | ×4.83 | ×2.00 | ×2.75 | ×2.12 | ×1.40 | ×2.88 | ×2.40 |
| Terra 6.1 | ×4.00 | ×2.44 | ×4.74 | ×2.83 | ×1.75 | ×3.00 | ×2.96 |
| Sonnet 5.5 | ×5.29 | ×2.02 | ×2.58 | ×1.83 | ×1.60 | ×2.93 | ×2.41 |
| Haiku 5.5 | ×4.62 | ×2.00 | ×3.00 | ×2.74 | ×3.00 | ×3.04 | ×2.96 |
| DeepSeek 4.1F | ×4.05 | ×2.00 | ×3.61 | ×2.31 | ×2.25 | ×3.31 | ×2.73 |
| Hydrogen | ×5.16 | ×2.42 | ×2.74 | ×2.12 | ×1.50 | ×3.00 | ×2.56 |
| old Sonnet subagent | ×4.38 | ×2.00 | ×3.46 | ×1.73 | ×1.60 | ×2.67 | ×2.43 |
| old Terra (batched) | ×3.79 | ×1.98 | ×6.48 | ×2.53 | ×3.00 | ×3.46 | ×3.26 |
| median: Sol 6.2 + Sonnet 5.5 + DeepSeek 4.1F | ×4.59 | ×2.00 | ×2.75 | ×2.12 | ×1.60 | ×2.88 | ×2.44 |
| median: Sol 6.2 + Sonnet 5.5 + Hydrogen | ×4.90 | ×2.02 | ×2.66 | ×1.83 | ×1.50 | ×2.97 | ×2.35 |
| median: Sol 6.2 + Haiku 5.5 + DeepSeek 4.1F | ×4.37 | ×2.00 | ×3.00 | ×2.45 | ×2.25 | ×3.00 | ×2.70 |
| median: Sol 6.2 + Haiku 5.5 + Hydrogen | ×5.16 | ×2.00 | ×2.83 | ×2.12 | ×1.50 | ×3.00 | ×2.48 |
| median: Terra 6.1 + Sonnet 5.5 + DeepSeek 4.1F | ×4.24 | ×2.02 | ×3.88 | ×2.31 | ×1.75 | ×3.42 | ×2.66 |
| median: Terra 6.1 + Sonnet 5.5 + Hydrogen | ×4.90 | ×2.02 | ×2.74 | ×1.83 | ×1.60 | ×3.00 | ×2.40 |
| median: Terra 6.1 + Haiku 5.5 + DeepSeek 4.1F | ×4.24 | ×2.00 | ×3.88 | ×2.58 | ×2.40 | ×3.31 | ×2.90 |
| median: Terra 6.1 + Haiku 5.5 + Hydrogen | ×4.62 | ×2.02 | ×3.00 | ×2.74 | ×1.75 | ×3.00 | ×2.66 |

## Correlation of logs

| Coder | Jira issues (30) | METR tasks (13) | SWE-bench Verified (8) | Terminal-Bench 2 (10) | Finance questions (9) | All |  |
|---|---|---|---|---|---|---|
| Sol 6.2 | 0.42 | 0.72 | 0.38 | 0.70 | 0.23 | 0.76 |
| Terra 6.1 | 0.48 | 0.59 | 0.17 | 0.70 | 0.07 | 0.74 |
| Sonnet 5.5 | 0.35 | 0.53 | 0.69 | 0.75 | 0.20 | 0.76 |
| Haiku 5.5 | 0.44 | 0.44 | -0.20 | 0.59 | 0.30 | 0.72 |
| DeepSeek 4.1F | 0.47 | 0.51 | 0.44 | 0.59 | 0.23 | 0.73 |
| Hydrogen | 0.35 | 0.63 | 0.42 | 0.71 | 0.18 | 0.74 |
| old Sonnet subagent | 0.34 | 0.61 | 0.28 | 0.81 | 0.44 | 0.76 |
| old Terra (batched) | 0.37 | 0.65 | 0.19 | 0.67 | 0.30 | 0.71 |
| median: Sol 6.2 + Sonnet 5.5 + DeepSeek 4.1F | 0.41 | 0.62 | 0.55 | 0.68 | 0.12 | 0.76 |
| median: Sol 6.2 + Sonnet 5.5 + Hydrogen | 0.39 | 0.64 | 0.51 | 0.79 | 0.24 | 0.76 |
| median: Sol 6.2 + Haiku 5.5 + DeepSeek 4.1F | 0.46 | 0.51 | 0.25 | 0.66 | 0.31 | 0.75 |
| median: Sol 6.2 + Haiku 5.5 + Hydrogen | 0.46 | 0.65 | 0.25 | 0.70 | 0.19 | 0.76 |
| median: Terra 6.1 + Sonnet 5.5 + DeepSeek 4.1F | 0.43 | 0.52 | 0.40 | 0.62 | 0.17 | 0.74 |
| median: Terra 6.1 + Sonnet 5.5 + Hydrogen | 0.37 | 0.55 | 0.41 | 0.77 | 0.11 | 0.74 |
| median: Terra 6.1 + Haiku 5.5 + DeepSeek 4.1F | 0.44 | 0.53 | -0.09 | 0.58 | 0.29 | 0.73 |
| median: Terra 6.1 + Haiku 5.5 + Hydrogen | 0.42 | 0.45 | 0.13 | 0.59 | 0.07 | 0.72 |

## True time inside the stated range (point times only; target 80%)

| Coder | Jira issues (30) | METR tasks (13) | SWE-bench Verified (8) | Terminal-Bench 2 (10) | Finance questions (9) | All |  |
|---|---|---|---|---|---|---|
| Sol 6.2 | 40% | 92% | n/a | 60% | 67% | 58% |
| Terra 6.1 | 57% | 62% | n/a | 70% | 67% | 61% |
| Sonnet 5.5 | 43% | 85% | n/a | 80% | 67% | 61% |
| Haiku 5.5 | 30% | 62% | n/a | 40% | 44% | 40% |
| DeepSeek 4.1F | 47% | 69% | n/a | 60% | 67% | 56% |
| Hydrogen | 50% | 85% | n/a | 70% | 67% | 63% |
| old Sonnet subagent | 50% | 85% | n/a | 80% | 78% | 66% |
| old Terra (batched) | 47% | 69% | n/a | 60% | 56% | 55% |
| median: Sol 6.2 + Sonnet 5.5 + DeepSeek 4.1F | 47% | 92% | n/a | 60% | 67% | 61% |
| median: Sol 6.2 + Sonnet 5.5 + Hydrogen | 47% | 92% | n/a | 70% | 67% | 63% |
| median: Sol 6.2 + Haiku 5.5 + DeepSeek 4.1F | 40% | 69% | n/a | 60% | 67% | 53% |
| median: Sol 6.2 + Haiku 5.5 + Hydrogen | 43% | 85% | n/a | 60% | 67% | 58% |
| median: Terra 6.1 + Sonnet 5.5 + DeepSeek 4.1F | 47% | 69% | n/a | 70% | 67% | 58% |
| median: Terra 6.1 + Sonnet 5.5 + Hydrogen | 47% | 85% | n/a | 80% | 67% | 63% |
| median: Terra 6.1 + Haiku 5.5 + DeepSeek 4.1F | 43% | 69% | n/a | 50% | 67% | 53% |
| median: Terra 6.1 + Haiku 5.5 + Hydrogen | 47% | 69% | n/a | 50% | 67% | 55% |

## True time above the range (target 10%)

| Coder | Jira issues (30) | METR tasks (13) | SWE-bench Verified (8) | Terminal-Bench 2 (10) | Finance questions (9) | All |  |
|---|---|---|---|---|---|---|
| Sol 6.2 | 50% | 8% | n/a | 30% | 0% | 31% |
| Terra 6.1 | 30% | 8% | n/a | 0% | 0% | 16% |
| Sonnet 5.5 | 43% | 8% | n/a | 20% | 0% | 26% |
| Haiku 5.5 | 53% | 8% | n/a | 20% | 0% | 31% |
| DeepSeek 4.1F | 40% | 0% | n/a | 20% | 0% | 23% |
| Hydrogen | 40% | 0% | n/a | 30% | 0% | 24% |
| old Sonnet subagent | 37% | 0% | n/a | 10% | 0% | 19% |
| old Terra (batched) | 37% | 0% | n/a | 0% | 0% | 18% |
| median: Sol 6.2 + Sonnet 5.5 + DeepSeek 4.1F | 43% | 0% | n/a | 30% | 0% | 26% |
| median: Sol 6.2 + Sonnet 5.5 + Hydrogen | 43% | 0% | n/a | 30% | 0% | 26% |
| median: Sol 6.2 + Haiku 5.5 + DeepSeek 4.1F | 47% | 0% | n/a | 20% | 0% | 26% |
| median: Sol 6.2 + Haiku 5.5 + Hydrogen | 47% | 0% | n/a | 30% | 0% | 27% |
| median: Terra 6.1 + Sonnet 5.5 + DeepSeek 4.1F | 40% | 0% | n/a | 10% | 0% | 21% |
| median: Terra 6.1 + Sonnet 5.5 + Hydrogen | 40% | 0% | n/a | 20% | 0% | 23% |
| median: Terra 6.1 + Haiku 5.5 + DeepSeek 4.1F | 40% | 0% | n/a | 20% | 0% | 23% |
| median: Terra 6.1 + Haiku 5.5 + Hydrogen | 40% | 0% | n/a | 20% | 0% | 23% |

## Stability and cost

| Model | items ok (of 70) | repeat: median factor between calls (n) | re-sampled calls | output tokens per item (median) | cost per item (mean) | cost of trial |
|---|---|---|---|---|---|---|
| Sol 6.2 | 70 | ×1.00 (20) | 0 of 90 | 110 | $0.0030 | $0.27 |
| Terra 6.1 | 70 | ×1.20 (20) | 0 of 90 | 184 | $0.0019 | $0.17 |
| Sonnet 5.5 | 70 | ×1.00 (20) | 0 of 90 | 249 | $0.0051 | $0.46 |
| Haiku 5.5 | 70 | ×1.20 (20) | 0 of 90 | 378 | $0.0003 | $0.03 |
| DeepSeek 4.1F | 70 | ×1.22 (20) | 3 of 90 | 2014 | $0.0023 | $0.21 |
| Hydrogen | 70 | ×1.00 (20) | 0 of 90 | 1152 | $0.0106 | $0.95 |

Trial total: $2.10. Project total: $2.10 of $400.
