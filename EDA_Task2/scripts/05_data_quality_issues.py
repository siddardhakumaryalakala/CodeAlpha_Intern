# ============================================================
# 05_data_quality_issues.py
# PURPOSE: Detect potential data issues/problems to address
#          before further analysis.
# DATASET: Titanic
# ============================================================

import pandas as pd

print("=" * 60)
print("   STEP 5: DETECTING DATA QUALITY ISSUES")
print("=" * 60)

df = pd.read_csv("datasets/titanic.csv")

# ISSUE 1: Missing values
print("\n ISSUE CHECK 1: Missing Values")
print("-" * 40)
missing = df.isnull().sum()
missing_pct = (missing / len(df) * 100).round(1)
missing_report = pd.DataFrame({"Missing Count": missing, "Missing %": missing_pct})
missing_report = missing_report[missing_report["Missing Count"] > 0].sort_values(
    "Missing Count", ascending=False)
print(missing_report)

if len(missing_report) > 0:
    print("\n   PROBLEM FOUND: Some columns have missing data!")
    print("  SUGGESTED FIX:")
    print("     - 'age' → fill with median age (or median by group)")
    print("     - 'deck' → too many missing (~77%), consider dropping column")
    print("     - 'embarked'/'embark_town' → fill with most common port (mode)")

# ISSUE 2: Duplicate rows
print("\n ISSUE CHECK 2: Duplicate Rows")
print("-" * 40)
duplicates = df.duplicated().sum()
print(f"  Duplicate rows found: {duplicates}")
if duplicates > 0:
    print("   PROBLEM: Duplicates can skew your analysis!")
    print("   FIX: df.drop_duplicates()")
else:
    print("   No duplicates found.")

# ISSUE 3: Inconsistent / redundant columns
print("\n ISSUE CHECK 3: Redundant Columns")
print("-" * 40)
print("  'survived' (0/1) and 'alive' (no/yes) represent the SAME info")
print("  'class' (First/Second/Third) and 'pclass' (1/2/3) are duplicates")
print("   FIX: Drop one of each redundant pair to avoid confusion")

# ISSUE 4: Outliers (extreme values)
print("\n ISSUE CHECK 4: Outliers in Numeric Columns")
print("-" * 40)
for col in ["age", "fare"]:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    outlier_count = ((df[col] < lower) | (df[col] > upper)).sum()
    print(f"  {col}: {outlier_count} outliers (outside £{lower:.1f}–£{upper:.1f} range)" 
          if col == "fare" else
          f"  {col}: {outlier_count} outliers (outside {lower:.1f}–{upper:.1f} range)")

# ISSUE 5: Data type problems
print("\n ISSUE CHECK 5: Data Type Issues")
print("-" * 40)
print(f"  'survived' is stored as: {df['survived'].dtype} (should arguably be boolean/category)")
print(f"  'pclass' is stored as: {df['pclass'].dtype} (numeric, but really a category 1/2/3)")
print("  FIX: Convert categorical-looking numbers using .astype('category')")

# ISSUE 6: Class imbalance check (important for ML later)
print("\n ISSUE CHECK 6: Class Imbalance")
print("-" * 40)
survival_counts = df["survived"].value_counts()
print(survival_counts)
ratio = survival_counts.max() / survival_counts.min()
print(f"  Imbalance ratio: {ratio:.2f} : 1")
if ratio > 1.5:
    print("  Moderate imbalance — consider this if building a predictive model later.")

# FINAL DATA QUALITY REPORT
print("\n" + "=" * 60)
print(" FINAL DATA QUALITY REPORT")
print("=" * 60)
print(f"""
  Total rows:              {len(df)}
  Total columns:           {len(df.columns)}
  Columns with missing data: {len(missing_report)}
  Duplicate rows:           {duplicates}
  Redundant columns found:  2 pairs (survived/alive, class/pclass)
  Outliers in 'fare':       Yes (see above)
  Class imbalance:          {ratio:.2f}:1 (survived vs died)

  OVERALL: Dataset is mostly clean but needs minor preprocessing
  (handle missing age/deck values, drop redundant columns) before
  it's ready for modeling or deeper analysis.
""")
print(" Data quality check complete! EDA Task 2 finished")
