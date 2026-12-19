# SWYNEX — Analyze Sales and Margins

A reproducible analysis of a fictional retail practice dataset for SWYNEX Task 02.

## Project results

- Raw input: 525 rows
- Exact duplicate rows removed: 25
- Unique invalid rows excluded: 17
- Valid transactions analyzed: 483
- Net sales: 699,180.00 source currency units
- Cost of goods sold: 454,517.12 source currency units
- Gross profit: 244,662.88 source currency units
- Gross margin: 34.99%
- Return rate: 8.07%

The source files do not specify a currency; no currency symbol is assumed. This is fictional practice data, not real business performance.

## Repository files

- `analyze_sales.py` — reproducible Pandas analysis script.
- `Findings_Report.md` — executive summary, monthly/category/region findings, data preparation, assumptions and limitations.
- `validation_evidence.csv` — expected and observed results for three validation cases.

## Requirements

- Python 3.10+
- pandas
- numpy

Install dependencies:

```bash
python -m pip install pandas numpy
```

Run the analysis with the supplied raw CSV (eight required columns):

```bash
python analyze_sales.py retail-sales-raw.csv --output-dir analysis_output
```

The script writes cleaned records and monthly, category, regional, month-category and month-region-category summary CSVs to the output directory. It does not modify the input file.

## Calculation rules

- Net sales = quantity × unit_price for valid, non-returned rows.
- Cost of goods sold = quantity × unit_cost for the same rows.
- Gross profit = net sales − cost of goods sold.
- Gross margin = gross profit / net sales; N/A when net sales is zero.
- Return rate = returned valid transactions / all valid transactions.

## Data preparation

Exact duplicate rows are removed, keeping the first occurrence. Dates are parsed; region and category labels are trimmed and title-cased. Rows with missing required values or invalid constraints are excluded. Returned transactions remain in the valid population for return-rate calculations but contribute zero net sales and cost, following the supplied task guide.

## Validation

Three cases are documented in `validation_evidence.csv`: normal input, empty input and a synthetic negative-quantity constraint violation. All three passed in the recorded analysis.

## Limitations

- The Task 02 instructions refer to clean Task 01 rows, but a separate Task 01 cleaned output was not supplied with the Task 02 inputs; cleaning is therefore applied and documented in the analysis workflow.
- The dataset is fictional and should not be interpreted as actual company performance or a forecast.
- Currency is unspecified in the source data.
