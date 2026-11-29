# Sub-sample comparison (69 items; one Sonnet coder + GPT coder)

## Estimate ÷ true time (median)

| Source | n | A | B | C | D | E |
|---|---|---|---|---|---|---|
| Jira issues | 30 | ×0.37 | ×0.31 | ×0.48 | ×0.40 | ×0.42 |
| METR tasks | 12 | ×1.62 | ×2.03 | ×2.03 | ×1.49 | ×1.46 |
| SWE-bench Verified | 8 | ×2.40 | ×5.40 | ×4.55 | ×4.12 | ×4.21 |
| Terminal-Bench 2 | 10 | ×1.22 | ×1.69 | ×1.79 | ×1.39 | ×1.47 |
| Finance questions | 9 | ×1.96 | ×3.10 | ×3.11 | ×2.40 | ×2.45 |
| All items | 69 | ×1.22 | ×1.47 | ×1.31 | ×1.15 | ×1.28 |
| Spread across sources (factor) | | ×2.08 | ×2.94 | ×2.35 | ×2.37 | ×2.35 |

## Typical error (median absolute, factor)

| Source | n | A | B | C | D | E |
|---|---|---|---|---|---|---|
| Jira issues | 30 | ×4.04 | ×4.46 | ×3.54 | ×4.03 | ×4.26 |
| METR tasks | 12 | ×1.69 | ×2.03 | ×2.03 | ×1.79 | ×1.65 |
| SWE-bench Verified | 8 | ×2.86 | ×5.40 | ×4.55 | ×4.12 | ×4.21 |
| Terminal-Bench 2 | 10 | ×2.43 | ×2.77 | ×2.80 | ×2.44 | ×2.20 |
| Finance questions | 9 | ×1.96 | ×3.10 | ×3.11 | ×2.40 | ×2.45 |
| All items | 69 | ×2.83 | ×3.81 | ×3.11 | ×2.89 | ×2.75 |
| Mean over sources | | ×2.48 | ×3.35 | ×3.09 | ×2.81 | ×2.76 |

## Correlation of logs

| Source | n | A | B | C | D | E |
|---|---|---|---|---|---|---|
| Jira issues | 30 | 0.38 | 0.48 | 0.39 | 0.40 | 0.36 |
| METR tasks | 12 | 0.62 | 0.67 | 0.64 | 0.64 | 0.69 |
| SWE-bench Verified | 8 | 0.63 | 0.55 | 0.48 | 0.27 | 0.26 |
| Terminal-Bench 2 | 10 | 0.64 | 0.64 | 0.73 | 0.69 | 0.74 |
| Finance questions | 9 | 0.37 | 0.36 | 0.51 | 0.23 | 0.39 |
| All items | 69 | 0.75 | 0.74 | 0.75 | 0.75 | 0.76 |

## Stretch (slope of truth on estimate)

| Source | n | A | B | C | D | E |
|---|---|---|---|---|---|---|
| Jira issues | 30 | 0.95 | 1.55 | 1.03 | 1.08 | 1.03 |
| METR tasks | 12 | 0.55 | 0.62 | 0.64 | 0.67 | 0.74 |
| SWE-bench Verified | 8 | 1.96 | 1.93 | 1.67 | 0.86 | 0.84 |
| Terminal-Bench 2 | 10 | 1.12 | 1.23 | 1.24 | 1.12 | 1.27 |
| Finance questions | 9 | 0.56 | 0.60 | 0.87 | 0.36 | 0.70 |
| All items | 69 | 1.33 | 1.50 | 1.40 | 1.34 | 1.36 |

## True time inside the range (target 80%)

| Source | n | A | B | C | D | E |
|---|---|---|---|---|---|---|
| Jira issues | 30 | 25% | 23% | 42% | 42% | 48% |
| METR tasks | 12 | 54% | 42% | 46% | 62% | 75% |
| SWE-bench Verified | 8 | n/a | n/a | n/a | n/a | n/a |
| Terminal-Bench 2 | 10 | 50% | 40% | 60% | 60% | 70% |
| Finance questions | 9 | 67% | 22% | 28% | 61% | 67% |
| All items | 69 | 41% | 30% | 43% | 52% | 60% |

## True time above the range (target 10%)

| Source | n | A | B | C | D | E |
|---|---|---|---|---|---|---|
| Jira issues | 30 | 58% | 57% | 40% | 42% | 37% |
| METR tasks | 12 | 8% | 0% | 0% | 0% | 0% |
| SWE-bench Verified | 8 | n/a | n/a | n/a | n/a | n/a |
| Terminal-Bench 2 | 10 | 15% | 10% | 10% | 5% | 5% |
| Finance questions | 9 | 0% | 0% | 0% | 0% | 0% |
| All items | 69 | 33% | 30% | 21% | 21% | 19% |
