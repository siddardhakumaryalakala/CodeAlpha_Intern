# 📚 EXPLORATORY DATA ANALYSIS (EDA) — All Concepts Explained
================================================================

## 1. WHAT IS EDA?
EDA is the process of investigating a dataset to understand its main
characteristics — BEFORE you build models or draw conclusions. Think
of it as "getting to know" your data: what's in it, what's missing,
what looks interesting, and what looks broken.

## 2. WHY ASK QUESTIONS FIRST?
Jumping straight into code without questions leads to aimless analysis.
Good questions give your analysis DIRECTION. Examples:
  - "Does X affect Y?"
  - "Which group has the highest/lowest value?"
  - "Is there a relationship between these two variables?"

## 3. EXPLORING DATA STRUCTURE
Before analyzing, always check:
  - df.shape           → rows and columns count
  - df.dtypes           → data type of each column (int, float, object)
  - df.head()           → first few rows (sanity check)
  - df.describe()       → mean, median, std, min, max for numeric columns
  - df.info()           → quick overview of all columns + missing counts

## 4. TYPES OF VARIABLES
  - Numeric (continuous): age, fare, height — can do math on these
  - Numeric (discrete):   number of siblings, count of items
  - Categorical (nominal): gender, color — no inherent order
  - Categorical (ordinal): class (1st/2nd/3rd) — HAS inherent order

## 5. TRENDS, PATTERNS & ANOMALIES

### Trends
A trend is a general direction in the data over a variable.
Example: "As family size increases, survival rate decreases."

### Patterns
A pattern is a relationship that repeats or groups data meaningfully.
Example: "Women and children survived more often than men."

### Anomalies (Outliers)
Data points far outside the normal range. Detected using:
  - IQR Method: anything beyond Q1 - 1.5*IQR or Q3 + 1.5*IQR
  - Z-score Method: anything with |z-score| > 3
  - Visual: boxplots show outliers as individual dots

## 6. KEY VISUALIZATION TYPES FOR EDA
  Chart Type      | Best Used For
  ----------------|--------------------------------
  Histogram       | Distribution of one numeric variable
  Boxplot         | Spotting outliers, comparing groups
  Bar chart       | Comparing categories
  Scatter plot    | Relationship between two numeric variables
  Heatmap         | Correlation between many numeric variables
  Line chart      | Trends over time or ordered categories

## 7. HYPOTHESIS TESTING BASICS

### The Null & Alternative Hypothesis
  - H0 (Null): "There is NO effect/difference" (the boring assumption)
  - H1 (Alternative): "There IS an effect/difference" (what we suspect)

### P-value
The probability the pattern you see happened by RANDOM CHANCE.
  - p < 0.05  → unlikely to be random → REJECT H0 (pattern is real)
  - p >= 0.05 → could easily be random → FAIL TO REJECT H0

### Common Tests
  - Chi-Square Test  → for two CATEGORICAL variables (e.g., gender vs survived)
  - T-Test           → comparing the MEAN of a numeric variable between 2 groups
  - ANOVA            → comparing means across 3+ groups
  - Correlation (r)  → strength of relationship between 2 numeric variables
       r close to 1  → strong positive relationship
       r close to -1 → strong negative relationship
       r close to 0  → no relationship

## 8. COMMON DATA QUALITY ISSUES

  Issue              | How to Detect              | How to Fix
  -------------------|------------------------------|---------------------------
  Missing values     | df.isnull().sum()           | Fill (mean/median/mode) or drop
  Duplicate rows      | df.duplicated().sum()       | df.drop_duplicates()
  Wrong data types    | df.dtypes                   | df.astype()
  Outliers            | IQR or boxplot              | Investigate, cap, or remove
  Redundant columns   | Manual inspection           | Drop one of the duplicate pair
  Inconsistent labels | df['col'].unique()          | Standardize (e.g. "Male"→"male")
  Class imbalance     | df['col'].value_counts()    | Consider resampling for ML

## 9. EDA WORKFLOW SUMMARY (The Process)
  1. Ask questions you want answered
  2. Load and inspect the data structure
  3. Clean obvious issues (missing/duplicate data)
  4. Visualize distributions and relationships
  5. Spot trends, patterns, and outliers
  6. Test your hunches statistically
  7. Document findings + remaining data issues
  8. THEN move to deeper analysis or modeling

## 10. WHY EDA MATTERS
Skipping EDA is like building a house without checking the foundation.
You might build a beautiful model on broken data and get results that
are wrong, biased, or misleading. EDA catches these problems EARLY.
