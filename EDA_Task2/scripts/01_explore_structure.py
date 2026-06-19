# 01_explore_structure.py
# PURPOSE: Explore the data structure — variables & data types
# DATASET: Titanic (datasets/titanic.csv)
# ============================================================

import pandas as pd

print("=" * 60)
print("   STEP 1: EXPLORING DATA STRUCTURE")
print("=" * 60)

# Load the dataset
df = pd.read_csv("datasets/titanic.csv")

# Basic shape — how big is this dataset?
print(f"\n Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns")

# Column names and data types
print("\n Columns and Data Types:")
print("-" * 40)
for col in df.columns:
    print(f"  {col:<15} → {df[col].dtype}")

# First 5 rows
print("\n First 5 rows:")
print(df.head())

# Statistical summary of numeric columns
print("\n Summary Statistics (numeric columns):")
print(df.describe())

# Summary of categorical columns
print("\n Categorical Column Overview:")
cat_cols = df.select_dtypes(include=["object", "category"]).columns
for col in cat_cols:
    print(f"\n  {col}:")
    print(f"    Unique values: {df[col].nunique()}")
    print(f"    Top value: {df[col].mode()[0]} (appears {df[col].value_counts().iloc[0]} times)")

# Memory usage — useful for big datasets
print(f"\n Memory usage: {df.memory_usage(deep=True).sum() / 1024:.1f} KB")

