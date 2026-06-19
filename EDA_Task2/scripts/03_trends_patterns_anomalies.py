# 03_trends_patterns_anomalies.py
# PURPOSE: Identify trends, patterns, and anomalies (outliers)
#          using visualizations.
# DATASET: Titanic
# OUTPUT:  visuals/*.png
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 60)
print("   STEP 3: TRENDS, PATTERNS & ANOMALIES")
print("=" * 60)

df = pd.read_csv("datasets/titanic.csv")
sns.set_style("whitegrid")

# PATTERN 1: Survival rate by class & gender (combined)
print("\n Generating: Survival by Class & Gender chart...")
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="class", y="survived", hue="sex", errorbar=None)
plt.title("Survival Rate by Class and Gender")
plt.ylabel("Survival Rate")
plt.show()

# PATTERN 2: Age distribution
print("\n Generating: Age Distribution chart...")
plt.figure(figsize=(8, 5))
sns.histplot(df["age"].dropna(), bins=30, kde=True, color="steelblue")
plt.title("Age Distribution of Passengers")
plt.xlabel("Age")
plt.show()

# ANOMALY DETECTION: Fare outliers (boxplot)
print("\n Generating: Fare Outlier Boxplot...")
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="class", y="fare", color="lightcoral")
plt.title("Fare Distribution by Class (Outliers Visible as Dots)")
plt.show()

# Detect actual outlier values using IQR method
Q1 = df["fare"].quantile(0.25)
Q3 = df["fare"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers = df[(df["fare"] < lower_bound) | (df["fare"] > upper_bound)]
print(f"\n Fare Outliers Detected: {len(outliers)} passengers")
print(f"   Normal fare range: £{lower_bound:.2f} – £{upper_bound:.2f}")
print(f"   Highest fare paid: £{df['fare'].max():.2f}")

# CORRELATION HEATMAP — find relationships between variables
print("\n Generating: Correlation Heatmap...")
numeric_df = df.select_dtypes(include=["int64", "float64"])
plt.figure(figsize=(8, 6))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap of Numeric Variables")
plt.show()

# TREND: Survival rate by sibling/spouse count
print("\n Generating: Family Size vs Survival chart...")
df["family_size"] = df["sibsp"] + df["parch"]
plt.figure(figsize=(8, 5))
sns.lineplot(data=df.groupby("family_size")["survived"].mean().reset_index(),
             x="family_size", y="survived", marker="o", color="green")
plt.title("Survival Rate vs Family Size")
plt.xlabel("Family Size (siblings/spouses + parents/children)")
plt.ylabel("Survival Rate")
plt.show()

# Print key findings
print("\n" + "=" * 60)
print(" KEY PATTERNS FOUND:")
print("=" * 60)
print(f"  • Females survived at {df[df.sex=='female']['survived'].mean()*100:.0f}% vs")
print(f"    males at {df[df.sex=='male']['survived'].mean()*100:.0f}%")
print(f"  • 1st class survival: {df[df['class']=='First']['survived'].mean()*100:.0f}%")
print(f"    3rd class survival: {df[df['class']=='Third']['survived'].mean()*100:.0f}%")
print(f"  • {len(outliers)} fare outliers detected (very expensive tickets)")
print(f"  • Correlation between fare & survival: {df['fare'].corr(df['survived']):.2f}")
