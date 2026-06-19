# 04_hypothesis_testing.py
# PURPOSE: Test hypotheses & validate assumptions using
#          statistics (chi-square, t-test) and visualization.
# DATASET: Titanic
# ============================================================

import pandas as pd
from scipy import stats

print("=" * 60)
print("   STEP 4: HYPOTHESIS TESTING")
print("=" * 60)

df = pd.read_csv("datasets/titanic.csv")

print("""
 In EDA, we don't just LOOK at patterns — we TEST if they are
statistically real, or could have happened by random chance.

We use a significance level of 0.05 (5%):
  • p-value < 0.05  → the pattern is statistically significant 
  • p-value >= 0.05 → could be due to random chance 
""")

# HYPOTHESIS 1: Gender affects survival (Chi-Square Test)
print("-" * 60)
print("HYPOTHESIS 1: 'Gender affects survival chances'")
print("-" * 60)
print("  H0 (null):        Gender has NO effect on survival")
print("  H1 (alternative):  Gender DOES affect survival")

contingency = pd.crosstab(df["sex"], df["survived"])
chi2, p_value, dof, expected = stats.chi2_contingency(contingency)
print(f"\n  Chi-square statistic: {chi2:.2f}")
print(f"  P-value: {p_value:.6f}")
if p_value < 0.05:
    print("   RESULT: Reject H0 — Gender SIGNIFICANTLY affects survival!")
else:
    print("   RESULT: Fail to reject H0 — No significant effect.")

# HYPOTHESIS 2: Passenger class affects survival
print("\n" + "-" * 60)
print("HYPOTHESIS 2: 'Passenger class affects survival chances'")
print("-" * 60)
print("  H0 (null):        Class has NO effect on survival")
print("  H1 (alternative):  Class DOES affect survival")
contingency2 = pd.crosstab(df["class"], df["survived"])
chi2_2, p_value_2, dof2, expected2 = stats.chi2_contingency(contingency2)
print(f"\n  Chi-square statistic: {chi2_2:.2f}")
print(f"  P-value: {p_value_2:.6f}")
if p_value_2 < 0.05:
    print("   RESULT: Reject H0 — Class SIGNIFICANTLY affects survival!")
else:
    print("   RESULT: Fail to reject H0 — No significant effect.")

# ----------------------------------------------------------
# HYPOTHESIS 3: Survivors paid higher fares (T-Test)
# ----------------------------------------------------------
print("\n" + "-" * 60)
print("HYPOTHESIS 3: 'Survivors paid significantly higher fares'")
print("-" * 60)
print("  H0 (null):        No difference in average fare")
print("  H1 (alternative):  Survivors paid a different average fare")

survived_fares = df[df["survived"] == 1]["fare"].dropna()
died_fares = df[df["survived"] == 0]["fare"].dropna()

t_stat, p_value_3 = stats.ttest_ind(survived_fares, died_fares, equal_var=False)

print(f"\n  Survivors' average fare: £{survived_fares.mean():.2f}")
print(f"  Non-survivors' average fare: £{died_fares.mean():.2f}")
print(f"  T-statistic: {t_stat:.2f}")
print(f"  P-value: {p_value_3:.6f}")

if p_value_3 < 0.05:
    print("  RESULT: Reject H0 — Fare difference IS statistically significant!")
else:
    print("  RESULT: Fail to reject H0 — No significant difference.")

# ----------------------------------------------------------
# HYPOTHESIS 4: Age affects survival (T-Test)
# ----------------------------------------------------------
print("\n" + "-" * 60)
print("HYPOTHESIS 4: 'Younger passengers were more likely to survive'")
print("-" * 60)
print("  H0 (null):        No difference in average age")
print("  H1 (alternative):  Survivors were significantly younger")

survived_age = df[df["survived"] == 1]["age"].dropna()
died_age = df[df["survived"] == 0]["age"].dropna()

t_stat2, p_value_4 = stats.ttest_ind(survived_age, died_age, equal_var=False)

print(f"\n  Survivors' average age: {survived_age.mean():.1f} years")
print(f"  Non-survivors' average age: {died_age.mean():.1f} years")
print(f"  T-statistic: {t_stat2:.2f}")
print(f"  P-value: {p_value_4:.6f}")
if p_value_4 < 0.05:
    print("   RESULT: Reject H0 — Age difference IS statistically significant!")
else:
    print("   RESULT: Fail to reject H0 — No significant difference.")

# Summary table
print("\n" + "=" * 60)
print("HYPOTHESIS TESTING SUMMARY")
print("=" * 60)
results = [
    ("Gender affects survival", p_value),
    ("Class affects survival", p_value_2),
    ("Fare affects survival", p_value_3),
    ("Age affects survival", p_value_4),
]
for hypothesis, p in results:
    verdict = "SIGNIFICANT " if p < 0.05 else "NOT significant "
    print(f"  {hypothesis:<30} p={p:.5f}  → {verdict}")
