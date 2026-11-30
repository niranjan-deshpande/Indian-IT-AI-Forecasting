# Reasoning check: default effort vs xhigh (20 repeat items)

Plan and reading rule: `PLAN.md`, addendum. Same prompt and items as the trial; 'default' is the trial's first call (Sonnet effort high, Sol medium).

| Model | setting | reasoning tokens (median) | level | typical error | range coverage (point times) | cost per item |
|---|---|---|---|---|---|---|
| Sonnet 5.5 | default | 0 | ×0.45 | ×2.56 | 63% (19) | $0.0050 |
| Sonnet 5.5 | xhigh | 197 | ×0.37 | ×3.16 | 58% (19) | $0.0071 |
| Sol 6.2 | default | 0 | ×0.51 | ×2.69 | 58% (19) | $0.0027 |
| Sol 6.2 | xhigh | 332 | ×0.47 | ×2.80 | 58% (19) | $0.0066 |

## How far reasoning moves each estimate

| Model | median factor, xhigh vs default | median signed ratio | items moved by more than ×1.5 | two default calls (for comparison) |
|---|---|---|---|---|
| Sonnet 5.5 | ×1.13 | ×1.00 | 2 of 20 | ×1.00 |
| Sol 6.2 | ×1.11 | ×1.00 | 1 of 20 | ×1.00 |

Project total: $2.39 of $400.
