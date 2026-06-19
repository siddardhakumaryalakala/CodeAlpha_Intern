# 02_ask_meaningful_questions.py
# PURPOSE: Frame meaningful questions BEFORE deep analysis,
#          then answer them with simple aggregations.
# DATASET: Titanic
# ============================================================

import pandas as pd

print("=" * 60)
print("   STEP 2: ASKING MEANINGFUL QUESTIONS")
print("=" * 60)

df = pd.read_csv("datasets/titanic.csv")

print("""
  Q1. Did passenger class affect survival chances?
  Q2. Did gender affect survival chances?
  Q3. Did age affect survival chances (were children prioritized)?
  Q4. Did the price paid (fare) relate to survival?
  Q5. Did traveling alone vs with family affect survival?
  Q6. Which embarkation port had the most passengers?
""")

# Q1: Class vs Survival
print("\n Q1: Did passenger class affect survival?")
class_survival = df.groupby("class")["survived"].mean() * 100
print(class_survival.round(1).astype(str) + "%")

# Q2: Gender vs Survival
print("\n Did gender affect survival?")
gender_survival = df.groupby("sex")["survived"].mean() * 100
print(gender_survival.round(1).astype(str) + "%")

# Q3: Age vs Survival (children vs adults)
print("\n Q3: Were children prioritized?")
df["age_group"] = pd.cut(df["age"], bins=[0, 12, 18, 35, 60, 100],
                           labels=["Child (0-12)", "Teen (13-18)",
                                   "Adult (19-35)", "Middle-age (36-60)", "Senior (60+)"])
age_survival = df.groupby("age_group")["survived"].mean() * 100
print(age_survival.round(1).astype(str) + "%")

# Q4: Fare vs Survival
print("\n Q4: Did fare paid relate to survival?")
print(f"  Avg fare of SURVIVORS:     £{df[df['survived']==1]['fare'].mean():.2f}")
print(f"  Avg fare of NON-survivors: £{df[df['survived']==0]['fare'].mean():.2f}")

# Q5: Alone vs Family
print("\n Q5: Did traveling alone affect survival?")
alone_survival = df.groupby("alone")["survived"].mean() * 100
print(alone_survival.round(1).astype(str) + "%")

# Q6: Embarkation town
print("\n Q6: Which port had the most passengers?")
print(df["embark_town"].value_counts())
