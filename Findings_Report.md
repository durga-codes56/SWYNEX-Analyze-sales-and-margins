# Task 2 — Analyze Sales and Margins

## Executive summary

The supplied fictional retail dataset contains **525 raw rows**. After removing 25 exact duplicate rows and excluding 17 remaining rows that fail required-field or validity checks, **483 valid transactions** remain.

- **Net sales:** 699,180.00 source currency units
- **Cost of goods sold:** 454,517.12 source currency units
- **Gross profit:** 244,662.88 source currency units
- **Gross margin:** 34.99%
- **Valid returned transactions:** 39
- **Return rate:** 8.07%

The source files do not specify a currency, so no currency symbol is assigned.

## Monthly performance

| Month | Valid transactions | Net sales | Gross profit | Gross margin | Return rate |
|---|---:|---:|---:|---:|---:|
| 2026-01 | 96 | 122,380.00 | 43,818.59 | 35.81% | 8.33% |
| 2026-02 | 94 | 138,590.00 | 51,457.25 | 37.13% | 11.70% |
| 2026-03 | 92 | 150,400.00 | 49,831.21 | 33.13% | 6.52% |
| 2026-04 | 100 | 140,890.00 | 47,995.62 | 34.07% | 10.00% |
| 2026-05 | 101 | 146,920.00 | 51,560.21 | 35.09% | 3.96% |

## Category performance

| Category | Valid transactions | Net sales | Gross profit | Gross margin | Return rate |
|---|---:|---:|---:|---:|---:|
| Accessories | 113 | 155,730.00 | 53,451.66 | 34.32% | 9.73% |
| Electronics | 129 | 180,580.00 | 64,139.99 | 35.52% | 10.08% |
| Home | 125 | 190,450.00 | 68,606.18 | 36.02% | 6.40% |
| Office | 116 | 172,420.00 | 58,465.05 | 33.91% | 6.03% |

## Regional performance

| Region | Valid transactions | Net sales | Gross profit | Gross margin | Return rate |
|---|---:|---:|---:|---:|---:|
| East | 137 | 183,530.00 | 65,032.88 | 35.43% | 7.30% |
| North | 126 | 177,930.00 | 64,348.53 | 36.17% | 8.73% |
| South | 113 | 142,400.00 | 47,809.49 | 33.57% | 9.73% |
| West | 107 | 195,320.00 | 67,471.98 | 34.54% | 6.54% |

## Numerical findings

1. **Home is the strongest category by sales and gross profit:** net sales are 190,450.00 and gross profit is 68,606.18.
2. **March has the highest monthly net sales:** 150,400.00. January is the lowest at 122,380.00.
3. **May has the lowest return rate:** 3.96%; February is the highest at 11.70%.
4. **North has the highest regional gross margin:** 36.17%; South has the lowest at 33.57%.

## Data preparation and exclusions

| Check | Count | Treatment |
|---|---:|---|
| Raw input rows | 525 | Original supplied file retained |
| Exact duplicate rows | 25 | Removed exact duplicates; first occurrence retained |
| Unique rows after deduplication | 500 | Intermediate dataset |
| Unique rows with invalid dates | 10 | Excluded because month grouping is not possible |
| Unique rows with missing unit price | 8 | Excluded because sales and profit cannot be calculated |
| Overlap of invalid date and missing price | 1 | Counted once in exclusions |
| Valid cleaned rows | 483 | Used for analysis |
| Excluded unique rows | 17 | 500 less 483 |

Category and region text was trimmed and title-cased to consolidate values such as `home ` and `Home`. The 39 valid returned transactions remain in the valid-transaction population for return-rate calculations, but are excluded from net sales and cost calculations as instructed.

## Definitions and assumptions

- Net sales = sum(quantity × unit_price) for valid non-returned rows.
- Cost of goods sold = sum(quantity × unit_cost) for the same rows.
- Gross profit = net sales − cost of goods sold.
- Gross margin % = gross profit / net sales; N/A if net sales is zero.
- Return rate = returned valid transactions / all valid transactions.
- Validity constraints: quantity > 0; unit_price >= 0; unit_cost >= 0; unit_cost <= unit_price; returned must be 0 or 1; required identifiers, dates, region, category and numeric fields must be present.
- The brief says to use clean rows from Task 01, but no Task 01 cleaned output was included in the supplied files. Therefore this work applies and documents a transparent cleaning process to the supplied raw practice dataset.
- The dataset is explicitly a fictional practice case. Findings should not be treated as real business performance or forecasts.

## Validation

All three required test cases passed:
- T01 normal input: aggregate totals and ratios reconciled.
- T02 empty input: zero valid rows; gross margin safely reports N/A.
- T03 constraint violation: a synthetic negative-quantity row was excluded and baseline totals remained unchanged.

See `validation_evidence.csv` for expected results, observed results and evidence.
