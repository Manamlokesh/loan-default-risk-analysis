# Loan Default Risk Analysis

Practice project on **synthetic data**, built with AI assistance. No employer or customer data.

## Business question
Which loan segments default most often?

## Tools
Python, SQL (SQLite), pandas, Matplotlib

## Run
```bash
pip install -r requirements.txt
python analysis.py
```
The script creates loans.csv and chart.png and prints the result tables.

## Results (50,000 synthetic loans)
- Default rate rises from 4.4% (grade A) to 29.1% (grade E).
- Small business loans default most often (18.4%).
- Income under 40k: 13.2%. Income 90k+: 9.7%.

## Daily workflow
1. Pick one question or improvement.
2. Write or change the code, with comments.
3. Run it and check the numbers.
4. Commit with a short, clear message.
5. Add a line to the development log.

## Development log
- 2026-12-08: First version: data generator, SQL analysis, chart and documentation.

## Next steps
- Add default rate by debt-to-income band.
- Build a Power BI dashboard.

## Limitations
The findings reflect assumptions in the data generator, not real banking behaviour.
