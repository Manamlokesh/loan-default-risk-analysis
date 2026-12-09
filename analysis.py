"""Credit risk and loan default analysis on SYNTHETIC data."""
import sqlite3                      # lightweight SQL engine, no server needed
import numpy as np                  # random data generation
import pandas as pd                 # tables
import matplotlib
matplotlib.use("Agg")               # draw charts without a screen
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)     # fixed seed so results are repeatable
N = 50_000                          # number of loans

# --- 1. Generate loans ---
grade = rng.choice(list("ABCDE"), N, p=[.22, .30, .25, .15, .08])
income = rng.lognormal(11.0, 0.45, N).round(-2)   # annual income, USD
amount = rng.integers(1_000, 40_000, N)           # loan amount, USD
purpose = rng.choice(["debt_consolidation", "credit_card", "home_improvement",
                      "small_business", "auto"], N, p=[.45, .22, .15, .08, .10])
dti = rng.normal(18, 7, N).clip(0, 45).round(1)   # debt-to-income %

# Default probability: ASSUMED relationships, not real-world facts
base = pd.Series(grade).map({"A": .04, "B": .08, "C": .13, "D": .20, "E": .28}).to_numpy()
p = (base + 0.002 * (dti - 18) + np.where(purpose == "small_business", .07, 0)
     - np.where(income > 90_000, .03, 0))
default = (rng.random(N) < p.clip(.01, .9)).astype(int)

df = pd.DataFrame(dict(grade=grade, income=income, amount=amount,
                       purpose=purpose, dti=dti, defaulted=default))
df.to_csv("loans.csv", index=False)

# --- 2. Analyse with SQL ---
con = sqlite3.connect(":memory:")
df.to_sql("loans", con, index=False)
rate = "COUNT(*) AS loans, ROUND(100.0*AVG(defaulted),1) AS default_pct"
queries = {
    "By grade": f"SELECT grade, {rate} FROM loans GROUP BY grade ORDER BY grade",
    "By purpose": f"SELECT purpose, {rate} FROM loans GROUP BY purpose ORDER BY default_pct DESC",
    # CASE builds income bands before grouping
    "By income band": f"""SELECT CASE WHEN income < 40000 THEN '1: under 40k'
                          WHEN income < 90000 THEN '2: 40k-90k' ELSE '3: 90k+' END AS band,
                          {rate} FROM loans GROUP BY band ORDER BY band""",
}
results = {name: pd.read_sql(q, con) for name, q in queries.items()}
for name, table in results.items():
    print(name, table, sep="\n")

# --- 3. Chart ---
g = results["By grade"]
plt.bar(g.grade, g.default_pct)
plt.title("Default rate by loan grade (synthetic data)")
plt.ylabel("Default rate %")
plt.savefig("chart.png", dpi=150, bbox_inches="tight")
