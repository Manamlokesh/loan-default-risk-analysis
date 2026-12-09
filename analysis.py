# Loan default analysis (made-up data)
import sqlite3
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)  # same results every run
N = 50_000

# make the loans
grade = rng.choice(list("ABCDE"), N, p=[.22, .30, .25, .15, .08])
income = rng.lognormal(11.0, 0.45, N).round(-2)
amount = rng.integers(1_000, 40_000, N)
purpose = rng.choice(["debt_consolidation", "credit_card", "home_improvement",
                      "small_business", "auto"], N, p=[.45, .22, .15, .08, .10])
dti = rng.normal(18, 7, N).clip(0, 45).round(1)

# chance of default - numbers I assumed
base = pd.Series(grade).map({"A": .04, "B": .08, "C": .13, "D": .20, "E": .28}).to_numpy()
p = (base + 0.002 * (dti - 18)
     + np.where(purpose == "small_business", .07, 0)
     - np.where(income > 90_000, .03, 0))
default = (rng.random(N) < p.clip(.01, .9)).astype(int)

df = pd.DataFrame(dict(grade=grade, income=income, amount=amount,
                       purpose=purpose, dti=dti, defaulted=default))
df.to_csv("loans.csv", index=False)

con = sqlite3.connect(":memory:")
df.to_sql("loans", con, index=False)

cols = "COUNT(*) AS loans, ROUND(100.0*AVG(defaulted),1) AS default_pct"

by_grade = pd.read_sql(f"SELECT grade, {cols} FROM loans GROUP BY grade ORDER BY grade", con)
by_purpose = pd.read_sql(f"SELECT purpose, {cols} FROM loans GROUP BY purpose ORDER BY default_pct DESC", con)
by_income = pd.read_sql(f"""
    SELECT CASE WHEN income < 40000 THEN '1: under 40k'
                WHEN income < 90000 THEN '2: 40k-90k'
                ELSE '3: 90k+' END AS band, {cols}
    FROM loans GROUP BY band ORDER BY band""", con)

print(by_grade, by_purpose, by_income, sep="\n\n")

plt.bar(by_grade.grade, by_grade.default_pct)
plt.title("Default rate by loan grade (synthetic data)")
plt.ylabel("Default rate %")
plt.savefig("chart.png", dpi=150, bbox_inches="tight")
