## Validation, by source

| Source | n | corr. | estimate ÷ truth (median) | slope est. on truth | stretch (95% CI) | scatter after own fit | typical error, uncorrected |
|---|---|---|---|---|---|---|---|
| jira_issue | 100 | 0.42 | ×0.33 | 0.18 | 0.98 (0.55 to 1.39) | ×4.5 | ×5.5 |
| metr_hcast | 13 | 0.57 | ×0.99 | 0.52 | 0.63 (0.23 to 1.43) | ×2.5 | ×2.5 |
| swe-bench-verified | 48 | 0.71 | ×1.39 | 0.42 | 1.20 (0.95 to 1.42) | ×2.4 | ×2.4 |
| terminal-bench-2.0 | 34 | 0.68 | ×0.83 | 0.29 | 1.62 (1.03 to 2.11) | ×3.2 | ×3.4 |
| vals_finance_agent | 50 | 0.72 | ×1.67 | 0.50 | 1.05 (0.82 to 1.30) | ×1.8 | ×2.4 |
| all validation | 245 | 0.79 | ×1.00 | 0.43 | 1.44 (1.29 to 1.58) | ×3.4 | ×3.7 |

Pooled correction: ln(true) = -1.62 + 1.44 ln(estimate)

## Leave-one-source-out

| Held-out source | typical error, uncorrected | corrected (fit on other sources) | fit used |
|---|---|---|---|
| jira_issue | ×5.46 | ×5.20 | -1.27 + 1.29·ln E |
| metr_hcast | ×2.49 | ×3.24 | -1.83 + 1.49·ln E |
| swe-bench-verified | ×2.43 | ×2.59 | -1.57 + 1.44·ln E |
| terminal-bench-2.0 | ×3.36 | ×3.11 | -1.60 + 1.43·ln E |
| vals_finance_agent | ×2.38 | ×2.17 | -1.15 + 1.35·ln E |
