# Loan Default Risk Analysis

I made this to get more practice with SQL and pandas. The question I started with was simple: which loans are more likely to default?

I didn't use any real bank data. The script creates 50,000 fake loans and I analyse those.

## Running it

```
pip install -r requirements.txt
python analysis.py
```

You'll see three tables in the terminal, and you'll get `loans.csv` and `chart.png` in the same folder.

## What I found

The loan grade made the biggest difference. Only 4.4% of grade A loans defaulted, compared with 29.1% of grade E.

Small business loans were the riskiest type at 18.4%. Income mattered too: 13.2% of people earning under 40k defaulted, against 9.7% for 90k and above.

One thing to keep in mind: I set the rules that generate the data, so these results reflect my assumptions, not how real borrowers behave.

## What I want to add next

I haven't looked at debt-to-income yet, so that's next. After that I'd like to build a Power BI dashboard for it.
