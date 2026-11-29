# Economic Index comparison (exploratory, 2026-11-17)

Tasks with our D and S: 1556 in 79 occupations. Listed in the Index: 453 (Claude.ai), 447 (API). With an automation share: 451 (Claude.ai), 442 (API).

## Rank correlation with each Index outcome (95% CI, bootstrap over occupations)

| Outcome | n | Our delegable share D | Our net saving S | Our in-scope flag only | Eloundou β (human labels) | Eloundou β (GPT-4 labels) |
|---|---|---|---|---|---|---|
| Automation share of use, Claude.ai (primary) | 393 | -0.07 (-0.17 to 0.04) | -0.05 (-0.14 to 0.06) | 0.03 (-0.09 to 0.15) | -0.15 (-0.26 to -0.04) | 0.15 (0.04 to 0.26) |
| Directive share of use, Claude.ai | 393 | 0.04 (-0.07 to 0.17) | 0.02 (-0.09 to 0.14) | 0.08 (-0.05 to 0.20) | -0.14 (-0.24 to -0.05) | 0.14 (0.05 to 0.24) |
| AI autonomy score, Claude.ai | 394 | 0.03 (-0.08 to 0.13) | -0.03 (-0.13 to 0.07) | 0.21 (0.12 to 0.28) | -0.11 (-0.22 to -0.00) | 0.18 (0.05 to 0.30) |
| Task appears in the Index, Claude.ai | 1423 | 0.30 (0.23 to 0.36) | 0.27 (0.20 to 0.33) | 0.29 (0.23 to 0.35) | 0.36 (0.31 to 0.42) | 0.36 (0.29 to 0.42) |
| Share of all use, Claude.ai | 1423 | 0.22 (0.16 to 0.28) | 0.22 (0.16 to 0.28) | 0.23 (0.19 to 0.28) | 0.29 (0.25 to 0.34) | 0.26 (0.20 to 0.32) |
| Automation share of use, API | 388 | -0.05 (-0.16 to 0.07) | -0.06 (-0.16 to 0.06) | 0.04 (-0.08 to 0.16) | -0.22 (-0.31 to -0.12) | 0.03 (-0.09 to 0.16) |
| Task appears in the Index, API | 1423 | 0.31 (0.25 to 0.37) | 0.29 (0.23 to 0.35) | 0.31 (0.25 to 0.37) | 0.32 (0.25 to 0.38) | 0.38 (0.31 to 0.44) |
| Share of all use, API | 1423 | 0.24 (0.18 to 0.29) | 0.22 (0.16 to 0.28) | 0.22 (0.17 to 0.27) | 0.25 (0.20 to 0.31) | 0.28 (0.21 to 0.35) |

## Does our measure add to Eloundou's? (share of rank variance explained)

| Outcome | n | Eloundou β only (both versions) | plus our D and S | gain (95% CI) | D and S only | plus Eloundou | gain (95% CI) |
|---|---|---|---|---|---|---|---|
| Automation share of use, Claude.ai (primary) | 393 | 0.056 | 0.065 | +0.009 (+0.001 to +0.040) | 0.007 | 0.065 | +0.058 (+0.026 to +0.114) |
| Directive share of use, Claude.ai | 393 | 0.050 | 0.055 | +0.005 (+0.000 to +0.038) | 0.006 | 0.055 | +0.049 (+0.019 to +0.102) |
| AI autonomy score, Claude.ai | 394 | 0.053 | 0.086 | +0.033 (+0.009 to +0.072) | 0.042 | 0.086 | +0.044 (+0.013 to +0.098) |
| Task appears in the Index, Claude.ai | 1423 | 0.166 | 0.175 | +0.009 (+0.002 to +0.023) | 0.094 | 0.175 | +0.081 (+0.054 to +0.114) |
| Share of all use, Claude.ai | 1423 | 0.100 | 0.104 | +0.004 (+0.000 to +0.015) | 0.050 | 0.104 | +0.053 (+0.035 to +0.078) |
| Automation share of use, API | 388 | 0.053 | 0.054 | +0.001 (+0.000 to +0.023) | 0.003 | 0.054 | +0.051 (+0.021 to +0.104) |
| Task appears in the Index, API | 1423 | 0.159 | 0.169 | +0.010 (+0.003 to +0.024) | 0.099 | 0.169 | +0.070 (+0.041 to +0.103) |
| Share of all use, API | 1423 | 0.092 | 0.098 | +0.006 (+0.001 to +0.019) | 0.057 | 0.098 | +0.041 (+0.018 to +0.070) |

## An input: our task length against the Index's time without AI

403 tasks. Rank correlation 0.63 (0.55 to 0.70). Our median work-item length is 90 min; the Index's median is 282 min (assuming its unit is hours). Median of ours ÷ theirs: ×0.30. Both are LLM estimates, and ours is the length of one work item while theirs is the time for what the user asked Claude to do.

## Occupation level (79 occupations; importance-weighted means; rank correlations, no CI)

| Outcome | n | D | S | Eloundou β (human) |
|---|---|---|---|---|
| Share of all Claude.ai use on the occupation's tasks | 79 | 0.39 | 0.38 | 0.60 |
| Share of all API use on the occupation's tasks | 79 | 0.33 | 0.34 | 0.57 |
| Automation share, Claude.ai (use-weighted) | 75 | -0.21 | -0.17 | -0.21 |
| Automation share, API (use-weighted) | 73 | -0.12 | -0.07 | -0.06 |

Rank correlation between our measures and Eloundou's across tasks: D 0.46, S 0.43 (human β); D 0.55, S 0.52 (GPT-4 β).
