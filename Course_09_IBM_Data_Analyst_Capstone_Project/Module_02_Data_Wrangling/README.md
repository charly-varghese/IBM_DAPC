# Module 02 – Data Wrangling

**Course:** IBM Data Analyst Professional Certificate  
**Project:** IBM Data Analyst Capstone Project  
**Module:** Module 02 – Data Wrangling  
**Labs Covered:** Lab 06 – Lab 11  
**Status:** Completed  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn  
**Development Environment:** VS Code, Jupyter Notebook, Python Virtual Environment

---

## 1. Module Overview

Data Wrangling is the process of transforming raw, incomplete, inconsistent, and unstructured data into a clean, reliable, and analysis-ready dataset.

Real-world datasets often contain duplicate records, missing values, inconsistent categorical entries, incorrect data types, outliers, and numerical variables with different measurement scales.

This module focuses on identifying data-quality issues, applying appropriate cleaning techniques, transforming variables, and preparing datasets for Exploratory Data Analysis (EDA), statistical analysis, visualization, and machine learning.

### Learning Objectives

- Identify and remove duplicate records.
- Detect and analyse missing values.
- Apply appropriate missing-value imputation techniques.
- Identify and correct inconsistent categorical data.
- Encode categorical variables.
- Apply numerical feature scaling and transformation.
- Perform feature engineering.
- Validate the quality of processed datasets.

---

## 2. Lab Index

| Lab | Topic | Main Concepts |
| --- | ----- | ------------- |

| Lab 06 | Finding Duplicates | Duplicate detection, inspection and removal |
| Lab 07 | Missing Value Analysis | Identifying and counting missing values |
| Lab 08 | Imputation and Visualization | Missing-value handling and categorical visualization |
| Lab 09 | Impute Missing Values | Mean, median, mode and forward-fill imputation |
| Lab 10 | Normalizing Data | Min-Max scaling, Z-score and log transformation |
| Lab 11 | Data Wrangling | Data cleaning, encoding and feature engineering |

---

## 3. Essential Python Libraries

```python
import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import MinMaxScaler, StandardScaler
```

| Library | Purpose |
| ------- | ------- |

| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations and transformations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Data preprocessing and feature scaling |

---

## 4. Dataset Loading and Initial Inspection

### 4.1 Load Dataset

```python
df = pd.read_csv("data/survey-data.csv")
```

### 4.2 Inspect Dataset

```python
display(df.head())
display(df.tail())

print("Dataset Shape:", df.shape)

df.info()
```

### 4.3 Examine Data Types

```python
display(df.dtypes)
```

### 4.4 Generate Summary Statistics

Numerical columns:

```python
display(df.describe())
```

All columns:

```python
display(df.describe(include='all'))
```

### Important Pandas Methods

| Method | Description |
| ------ | ----------- |

| `head()` | Displays the first records |
| `tail()` | Displays the last records |
| `shape` | Returns the number of rows and columns |
| `info()` | Displays dataset information |
| `dtypes` | Identifies column data types |
| `describe()` | Generates statistical summaries |
| `nunique()` | Counts unique values |
| `value_counts()` | Counts category frequencies |

---

## 5. Lab 06 – Finding Duplicates

## 5.1 Identify Duplicate Rows

```python
duplicate_count = df.duplicated().sum()

print("Total records:", len(df))
print("Duplicate rows:", duplicate_count)
```

By default, Pandas checks all columns to identify exact duplicate rows. The first occurrence is not marked as a duplicate.

## 5.2 Display Duplicate Records

```python
duplicate_rows = df[df.duplicated()]

display(duplicate_rows)
```

To display all records belonging to duplicate groups:

```python
all_duplicates = df[
    df.duplicated(keep=False)
]

display(all_duplicates)
```

## 5.3 Identify Duplicates Using Selected Columns

```python
duplicate_subset = df[
    df.duplicated(
        subset=['MainBranch', 'Employment'],
        keep=False
    )
]

display(duplicate_subset)
```

**Important:** Matching values in selected columns do not necessarily mean that two records represent the same person. The selected columns must genuinely define record uniqueness.

## 5.4 Remove Duplicate Rows

```python
df = df.drop_duplicates()

print("Updated dataset shape:", df.shape)
```

## 5.5 Verify Duplicate Removal

```python
print(
    "Remaining duplicate rows:",
    df.duplicated().sum()
)
```

### Lab 06 – Observed Results

| Metric | Result |
| ------ | -----: |

| Original records | 65,447 |
| Duplicate rows identified | 10 |
| Records after removal | 65,437 |
| Remaining duplicate rows | 0 |

### Key Learning

- Identify duplicates before removing them.
- Inspect duplicate records.
- Understand full-row duplicates versus partial matches.
- Select appropriate columns when checking record uniqueness.
- Validate the dataset after duplicate removal.

---

## 6. Missing Value Analysis

Missing values represent information that is unavailable or not recorded in a dataset.

Pandas commonly represents missing values using `NaN`, `None`, or `NaT`.

## 6.1 Identify Missing Values

```python
missing_values = df.isnull().sum()

display(missing_values)
```

Alternative:

```python
df.isna().sum()
```

## 6.2 Calculate Missing-Value Percentage

```python
missing_percentage = (
    df.isnull().sum() / len(df)
) * 100

display(missing_percentage)
```

## 6.3 Create a Missing-Value Summary

```python
missing_summary = pd.DataFrame({
    'Missing Values': df.isnull().sum(),
    'Missing Percentage': (
        df.isnull().sum() / len(df)
    ) * 100
})

missing_summary = missing_summary.sort_values(
    by='Missing Values',
    ascending=False
)

display(missing_summary)
```

## 6.4 Count Missing Values in a Specific Column

```python
column_name = 'CodingActivities'

missing_count = df[column_name].isnull().sum()

print("Column:", column_name)
print("Missing values:", missing_count)
```

## 6.5 Count Non-Missing Values

```python
non_missing_count = df[column_name].count()

print("Non-missing values:", non_missing_count)
```

### Data Validation Rule

```text
Total Records = Missing Records + Non-Missing Records
```

This relationship should hold for every column.

---

## 7. Missing-Value Imputation Techniques

Imputation is the process of replacing missing values with suitable estimated or representative values.

The selection of an imputation method depends on the data type, distribution, context, and analytical objective.

## 7.1 Mean Imputation

Mean is the arithmetic average of numerical observations.

```python
mean_value = df['ColumnName'].mean()

df['ColumnName'] = df['ColumnName'].fillna(
    mean_value
)
```

**Suitable for:** Numerical variables with relatively symmetric distributions and limited influence from extreme values.

## 7.2 Median Imputation

Median is the middle value in an ordered dataset.

```python
median_value = df['ConvertedCompYearly'].median()

df['ConvertedCompYearly'] = (
    df['ConvertedCompYearly'].fillna(
        median_value
    )
)
```

**Suitable for:** Numerical variables with skewed distributions or extreme values.

Observed median in the exercise:

```text
65000.0
```

## 7.3 Mode Imputation

Mode is the most frequently occurring value.

```python
mode_value = df['RemoteWork'].mode()[0]

df['RemoteWork'] = df['RemoteWork'].fillna(
    mode_value
)
```

**Suitable for:** Categorical variables.

Observed mode in the exercise:

```text
Hybrid (some remote, some in-person)
```

## 7.4 Forward Fill

Forward fill replaces missing values with the preceding available value.

```python
df['CodingActivities'] = (
    df['CodingActivities'].ffill()
)
```

Verify:

```python
print(
    df['CodingActivities'].isnull().sum()
)
```

**Important:** Forward fill is appropriate when observations have a meaningful sequence and the previous observation is a reasonable replacement. It should not automatically be applied to independent survey responses because it may copy one respondent's answer into another respondent's record.

## 7.5 Median Imputation for Multiple Numerical Columns

```python
numerical_columns = (
    df.select_dtypes(include='number').columns
)

imputation_columns = [
    col for col in numerical_columns
    if df[col].isnull().any()
]

missing_before = (
    df[imputation_columns].isnull().sum().sum()
)

median_values = df[imputation_columns].median()

df[imputation_columns] = (
    df[imputation_columns].fillna(median_values)
)

missing_after = (
    df[imputation_columns].isnull().sum().sum()
)

print("Missing before:", missing_before)
print("Missing after:", missing_after)
```

**Best Practice:** Do not automatically impute every numerical column. Identifier columns such as `ResponseId` should not be treated as ordinary numerical measurements.

---

## 8. Lab 10 – Normalizing Compensation Data

The survey dataset contains compensation-related columns such as:

- `Currency`
- `CompTotal`
- `ConvertedCompYearly`

`ConvertedCompYearly` represents annual compensation converted into a common currency in the dataset.

## 8.1 Identify Compensation Columns

```python
compensation_columns = [
    'Currency',
    'CompTotal',
    'ConvertedCompYearly'
]

display(df[compensation_columns].head())
```

## 8.2 Min-Max Scaling

Min-Max Scaling transforms numerical values into a specified range, normally 0 to 1.

### Formula

```text
X_scaled = (X - X_min) / (X_max - X_min)
```

### Implementation

```python
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()

df['ConvertedCompYearly_MinMax'] = (
    scaler.fit_transform(
        df[['ConvertedCompYearly']]
    ).ravel()
)
```

### Verification

```python
print(
    "Minimum:",
    df['ConvertedCompYearly_MinMax'].min()
)

print(
    "Maximum:",
    df['ConvertedCompYearly_MinMax'].max()
)

display(
    df['ConvertedCompYearly_MinMax'].describe()
)
```

Expected range:

```text
Minimum: 0.0
Maximum: 1.0
```

## 8.3 Z-Score Normalization

Z-score normalization, also known as standardization, transforms values using the mean and standard deviation.

### Formula_1

```text
Z = (X - Mean) / Standard Deviation
```

### Implementation_1

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

df['ConvertedCompYearly_Zscore'] = (
    scaler.fit_transform(
        df[['ConvertedCompYearly']]
    ).ravel()
)
```

### Verification_1

```python
print(
    "Mean:",
    df['ConvertedCompYearly_Zscore'].mean()
)

print(
    "Standard deviation:",
    df['ConvertedCompYearly_Zscore'].std()
)
```

Expected characteristics:

- Mean approximately 0.
- Population standard deviation approximately 1.

## 8.4 Log Transformation

Log transformation compresses large numerical values and can reduce positive skewness.

### Formula_2

```text
X_log = ln(1 + X)
```

### Implementation_2

```python
import numpy as np

df['ConvertedCompYearly_Log'] = np.log1p(
    df['ConvertedCompYearly']
)
```

`np.log1p()` calculates `log(1 + X)` and can handle zero values.

## 8.5 Compare Skewness

```python
print(
    "Original skewness:",
    df['ConvertedCompYearly'].skew()
)

print(
    "Log-transformed skewness:",
    df['ConvertedCompYearly_Log'].skew()
)
```

### Interpretation

| Skewness | Interpretation |
| -------- | -------------- |

| Approximately 0 | Symmetrical distribution |
| Positive | Right-skewed distribution |
| Negative | Left-skewed distribution |
| Large absolute value | Strong asymmetry |

A reduction in absolute skewness indicates reduced asymmetry. Log transformation does not guarantee a normally distributed result.

## 8.6 Compare Normalized Distributions

```python
fig, axes = plt.subplots(
    1, 3,
    figsize=(16, 5)
)

sns.histplot(
    df['ConvertedCompYearly'].dropna(),
    bins=50,
    ax=axes[0]
)

axes[0].set_title('Original Compensation')

sns.histplot(
    df['ConvertedCompYearly_MinMax'].dropna(),
    bins=50,
    ax=axes[1]
)

axes[1].set_title('Min-Max Scaling')

sns.histplot(
    df['ConvertedCompYearly_Zscore'].dropna(),
    bins=50,
    ax=axes[2]
)

axes[2].set_title('Z-Score Standardization')

plt.tight_layout()
plt.show()
```

### Scaling Comparison

| Technique | Purpose | Main Characteristics |
| --------- | ------- | -------------------- |

| Min-Max Scaling | Scale values to a fixed range | Sensitive to extreme values |
| Z-Score Standardization | Standardize numerical features | Mean approximately 0 and standard deviation approximately 1 |
| Log Transformation | Reduce positive skewness | Compresses large values |

**Machine Learning Best Practice:** Fit scalers and imputation methods on training data only. Apply the fitted transformations to validation and test data to avoid data leakage.

---

## 9. Lab 11 – Integrated Data Wrangling

This lab combines the main data preparation techniques into an integrated workflow.

## 9.1 Dataset Summary

```python
print("Dataset Shape:", df.shape)

print("Total Columns:", len(df.columns))

print(
    "Total Missing Values:",
    df.isnull().sum().sum()
)
```

## 9.2 Numerical Summary Statistics

```python
numerical_columns = df.select_dtypes(
    include='number'
)

display(numerical_columns.describe())
```

## 9.3 Identify Inconsistent Categorical Entries

Example: `Country`

```python
column_name = 'Country'

country_counts = df[column_name].value_counts(
    dropna=False
)

display(country_counts)
```

### Check Whitespace Inconsistencies

```python
country_values = df[column_name].dropna()

space_issues = country_values[
    country_values != country_values.str.strip()
]

print(
    "Values with extra spaces:",
    len(space_issues)
)
```

### Check Capitalization Variations

```python
country_variants = (
    country_values
    .groupby(
        country_values.str.strip().str.casefold()
    )
    .agg(lambda x: sorted(x.unique()))
)

inconsistent_cases = country_variants[
    country_variants.apply(len) > 1
]

display(inconsistent_cases)
```

### Standardize Whitespace

```python
df['Country'] = df['Country'].str.strip()
```

**Important:** Inspect suspected inconsistencies before modifying values. Do not change valid categories unnecessarily.

## 9.4 One-Hot Encoding

One-hot encoding converts categorical values into separate binary indicator columns.

```python
employment_encoded = pd.get_dummies(
    df['Employment'],
    prefix='Employment',
    dtype=int
)

display(employment_encoded.head())
```

Alternatively, encode directly into a new DataFrame:

```python
df_encoded = pd.get_dummies(
    df,
    columns=['Employment'],
    dtype=int
)
```

### Example

| Employment | Employed Full-Time | Student Full-Time |
| ---------- | -----------------: | ----------------: |

| Employed Full-Time | 1 | 0 |
| Student Full-Time | 0 | 1 |

**Key Point:** One-hot encoding avoids imposing an artificial numerical ranking on nominal categories.

## 9.5 Identify Columns with High Missing Values

```python
missing_summary = pd.DataFrame({
    'Missing Values': df.isnull().sum(),
    'Missing Percentage': (
        df.isnull().sum() / len(df)
    ) * 100
})

missing_summary = missing_summary.sort_values(
    by='Missing Percentage',
    ascending=False
)

display(missing_summary.head(15))
```

## 9.6 Feature Engineering – ExperienceLevel

Feature engineering creates meaningful new variables from existing data.

The `YearsCodePro` column contains numerical-looking strings and special categories such as:

- `Less than 1 year`
- Numerical values
- `More than 50 years`
- Missing values

### Step 1: Convert Values into Numeric Representation

```python
years = df['YearsCodePro'].replace({
    'Less than 1 year': '0',
    'More than 50 years': '51'
})

years = pd.to_numeric(
    years,
    errors='coerce'
)
```

### Step 2: Define Experience Categories

```python
conditions = [
    years.le(2),
    years.between(3, 5),
    years.between(6, 10),
    years.gt(10)
]

choices = [
    'Beginner',
    'Intermediate',
    'Advanced',
    'Expert'
]

df['ExperienceLevel'] = np.select(
    conditions,
    choices,
    default='Unknown'
)
```

### Step 3: Verify the New Feature

```python
display(
    df[['YearsCodePro', 'ExperienceLevel']].head(15)
)

display(
    df['ExperienceLevel'].value_counts()
)
```

### Classification Used in This Exercise

| Professional Coding Experience | Experience Level |
| ------------------------------ | ---------------- |

| 0–2 years | Beginner |
| 3–5 years | Intermediate |
| 6–10 years | Advanced |
| Above 10 years | Expert |
| Missing or unavailable | Unknown |

These are project-defined categories and can be adjusted according to the analytical requirements.

---

## 10. Essential Pandas Reference

| Operation | Syntax |
| --------- | ------ |

| Load CSV | `pd.read_csv()` |
| Display first rows | `df.head()` |
| Dataset dimensions | `df.shape` |
| Dataset information | `df.info()` |
| Data types | `df.dtypes` |
| Statistical summary | `df.describe()` |
| Summary of all columns | `df.describe(include='all')` |
| Missing-value count | `df.isnull().sum()` |
| Missing percentage | `df.isnull().mean() * 100` |
| Duplicate count | `df.duplicated().sum()` |
| Remove duplicates | `df.drop_duplicates()` |
| Remove missing rows | `df.dropna()` |
| Fill missing values | `df.fillna()` |
| Mean | `df['column'].mean()` |
| Median | `df['column'].median()` |
| Mode | `df['column'].mode()[0]` |
| Category frequency | `df['column'].value_counts()` |
| Unique values | `df['column'].unique()` |
| Unique count | `df['column'].nunique()` |
| Convert to numeric | `pd.to_numeric()` |
| One-hot encoding | `pd.get_dummies()` |
| Forward fill | `df['column'].ffill()` |
| Backward fill | `df['column'].bfill()` |
| Sort values | `df.sort_values()` |
| Rename columns | `df.rename()` |
| Drop columns | `df.drop(columns=[])` |
| Export CSV | `df.to_csv()` |

---

## 11. Common Mistakes and Best Practices

| Common Mistake | Recommended Practice |
| -------------- | -------------------- |

| Removing duplicates without inspection | Inspect duplicate records first |
| Using inappropriate subset columns | Define record uniqueness carefully |
| Replacing all missing values with zero | Select an appropriate imputation strategy |
| Using mean for highly skewed data | Consider median |
| Applying forward fill to unrelated survey responses | Use only when sequence is meaningful |
| Imputing identifier columns | Exclude identifiers from numerical imputation |
| Comparing compensation across different currencies | Validate currency and units |
| Assuming scaling removes outliers | Investigate outliers separately |
| Encoding before inspecting categories | Review unique values first |
| Fitting scalers on the entire dataset before splitting | Fit preprocessing on training data only |
| Overwriting original data | Preserve an untouched raw dataset |

---

## 12. Data Quality Validation Checklist

### Dataset Integrity

- [ ] Dataset loaded successfully.
- [ ] Dataset dimensions recorded.
- [ ] Column names inspected.
- [ ] Data types reviewed.
- [ ] Duplicate records investigated.
- [ ] Duplicate removal verified.

### Missing Values

- [ ] Missing values counted across columns.
- [ ] Missing percentages calculated.
- [ ] Important columns investigated.
- [ ] Appropriate imputation techniques selected.
- [ ] Missing values checked after imputation.

### Data Consistency

- [ ] Categorical values inspected.
- [ ] Whitespace inconsistencies checked.
- [ ] Capitalization variations checked.
- [ ] Data types converted where necessary.
- [ ] Invalid or irrelevant entries reviewed.

### Transformation

- [ ] Categorical variables encoded.
- [ ] Numerical features scaled where appropriate.
- [ ] Skewness investigated.
- [ ] Feature engineering completed.
- [ ] New features validated.

### Final Validation

- [ ] Dataset dimensions checked again.
- [ ] Statistical summaries reviewed.
- [ ] Visualizations inspected.
- [ ] Cleaning decisions documented.
- [ ] Processed data saved separately from raw data.

---

## 13. Key Concepts and Definitions

| Concept | Definition |
| ------- | ---------- |

| Data Cleaning | Correcting or removing inaccurate and problematic data |
| Data Wrangling | Preparing raw data for analysis |
| Duplicate Detection | Identifying repeated records |
| Missing-Value Analysis | Measuring incomplete observations |
| Imputation | Replacing missing values |
| Mean | Arithmetic average |
| Median | Middle observation |
| Mode | Most frequent value |
| Forward Fill | Using the preceding available observation |
| One-Hot Encoding | Converting categories into binary indicator variables |
| Feature Scaling | Adjusting numerical feature ranges |
| Min-Max Scaling | Mapping values to a specified range |
| Standardization | Transforming values using mean and standard deviation |
| Log Transformation | Compressing large numerical values |
| Feature Engineering | Creating meaningful features from existing data |
| Data Leakage | Using information from outside the training data during model preparation |

---

## 14. Module Learning Outcomes

After completing Module 02, the following practical skills have been developed:

1. Loading and inspecting datasets using Pandas.
2. Identifying and removing duplicate records.
3. Analysing missing values across multiple columns.
4. Applying mean, median, mode and forward-fill imputation.
5. Identifying categorical inconsistencies.
6. Encoding categorical variables using one-hot encoding.
7. Applying Min-Max scaling and Z-score standardization.
8. Applying log transformation to numerical data.
9. Comparing statistical distributions and skewness.
10. Creating new analytical features through feature engineering.
11. Validating data quality after preprocessing.
12. Documenting data preparation decisions.

---

## 15. Future Professional Applications

The techniques learned in this module provide a foundation for advanced work in several areas.

### Data Analytics

- Exploratory Data Analysis (EDA).
- Statistical analysis.
- Business intelligence reporting.
- Power BI data preparation.
- Data visualization.

### Data Engineering

- ETL and ELT pipelines.
- Data validation.
- Data quality monitoring.
- Schema and data-type management.
- Reproducible preprocessing workflows.

### Machine Learning and AI

- Feature preprocessing.
- Numerical scaling.
- Categorical encoding.
- Missing-value strategies.
- Training and testing pipelines.
- Feature engineering.

### Advanced Python

- Pandas automation.
- NumPy transformations.
- Scikit-learn preprocessing pipelines.
- Reusable data-cleaning functions.
- Automated data-quality checks.

---

## 16. Final Module Summary

Data Wrangling is not simply about removing missing values or deleting duplicate records. It is a systematic process of understanding the data, identifying quality issues, selecting appropriate corrective methods, transforming variables, and validating the results.

A reliable data preparation workflow must preserve the meaning of the original observations while making the dataset suitable for its intended analytical purpose.

### Core Principle

**Clean data is not merely data without missing values or duplicates. Clean data is data that is accurate, consistent, meaningful, traceable, and fit for its intended purpose.**

---

\*_Module 02 – Data Wrangling: COMPLETED_

**Course:** IBM Data Analyst Professional Certificate  
**Project:** IBM Data Analyst Capstone Project  
**Labs:** Lab 06 – Lab 11  
**Primary Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn and Scikit-learn
