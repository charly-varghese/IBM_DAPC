# Module 03 – Exploratory Data Analysis (EDA)

## IBM Data Analyst Professional Certificate – Course 09: Data Analyst Capstone Project

---

## 1.Module_Overview

This module focuses on **Exploratory Data Analysis (EDA)** using Python to examine, understand, analyze and visualize the Stack Overflow Developer Survey dataset.

Exploratory Data Analysis is an essential stage in the data analytics workflow. It helps analysts understand the characteristics of a dataset, identify patterns, investigate relationships between variables, detect anomalies and extract meaningful insights before proceeding to advanced statistical analysis or predictive modelling.

Through four hands-on laboratories (Lab 12–Lab 15), this module develops practical skills in:

- Understanding dataset structure and distributions.
- Identifying and handling missing values.
- Analyzing categorical and numerical variables.
- Creating statistical visualizations.
- Investigating job satisfaction and programming language preferences.
- Analyzing remote work trends across countries.
- Performing cross-tabulation analysis.
- Detecting and handling compensation outliers.
- Calculating statistical measures and correlations.
- Interpreting relationships between professional experience, compensation and job satisfaction.

**Primary objective:** Develop a structured and evidence-based understanding of developer survey data through statistical analysis and visualization.

---

## 2. Dataset Information

**Dataset:** Stack Overflow Developer Survey Dataset

| Attribute | Details |
| --------- | ------- |

| Dataset type | Developer Survey |
| Initial records | 65,437 |
| Initial columns | 114 |
| Total observations | 65,437 respondents |
| Categorical variables | Employment, Age, RemoteWork, EdLevel, etc. |
| Numerical variables | WorkExp, ConvertedCompYearly, JobSat, etc. |
| Primary analytical focus | Developer demographics, employment, compensation, experience and job satisfaction |

The dataset contains information about developers' professional backgrounds, employment arrangements, programming languages, educational qualifications, compensation and job satisfaction.

### Important analytical variables

| Column | Description |
| ------ | ----------- |

| `Age` | Respondent age category |
| `Employment` | Employment status |
| `RemoteWork` | Remote, hybrid or in-person working arrangement |
| `Country` | Respondent's country |
| `EdLevel` | Highest educational qualification |
| `LanguageHaveWorkedWith` | Programming languages currently used |
| `LanguageWantToWorkWith` | Programming languages respondents want to use |
| `JobSat` | Overall job satisfaction |
| `WorkExp` | Years of professional work experience |
| `ConvertedCompYearly` | Converted annual compensation |
| `JobSatPoints_1` | Job satisfaction-related numerical survey measure |

**Note:** The original dataset contains 114 columns. Individual labs use selected variables depending on their analytical objectives.

---

## 3. Technical Environment and Libraries

The practical exercises were completed using Python and Jupyter Notebooks in Visual Studio Code.

### Technologies Used

- Python 3.14
- Jupyter Notebook
- Visual Studio Code
- Pandas
- NumPy
- Matplotlib
- Seaborn

### Importing Required Libraries

```python
import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

import os
```

### Purpose of the Libraries

| Library | Purpose |
| ------- | ------- |

| Pandas | Data manipulation, cleaning and statistical analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization and plotting |
| Seaborn | Statistical visualization |
| OS | File and directory operations |

---

## 4. Laboratory Exercises

## Lab 12 – Exploratory Data Analysis

**Focus:** Understanding data distributions, job satisfaction, programming language preferences and remote work patterns.

### 4.1 Dataset Examination

Examined the structure and characteristics of the dataset using:

```python
df.shape
df.columns
df.dtypes
df.info()
df.describe(include='all')
df.head()
```

These functions help understand:

- Number of records and columns.
- Available variables and their data types.
- Dataset memory usage.
- Numerical summary statistics.
- Distribution of categorical variables.

### 4.2 Missing Data Analysis

Identified missing values across dataset columns.

```python
missing_summary = pd.DataFrame({
    'Missing Count': df.isnull().sum(),
    'Missing Percentage': df.isnull().mean() * 100
})

missing_summary = missing_summary.sort_values(
    by='Missing Percentage',
    ascending=False
)
```

**Learning outcome:** Understood how missing values affect data completeness and how missing-value patterns should be examined before selecting an appropriate treatment strategy.

### 4.3 Key Variable Distribution Analysis

Analyzed three important variables:

- `Employment`
- `JobSat`
- `YearsCodePro`

Used:

```python
df['Employment'].value_counts()
df['JobSat'].value_counts()
df['YearsCodePro'].value_counts()
```

**Learning outcome:** Developed an understanding of employment categories, job satisfaction scores and professional coding experience distributions.

### 4.4 Job Satisfaction Visualization

Created a pie chart to visualize the distribution of job satisfaction scores.

```python
job_sat_counts = df['JobSat'].value_counts().sort_index()

plt.figure(figsize=(10, 8))

plt.pie(
    job_sat_counts,
    labels=job_sat_counts.index,
    autopct='%1.1f%%',
    startangle=90
)

plt.title('Distribution of Job Satisfaction Scores')
plt.show()
```

**Key finding:**

- Score 8 represented approximately 25.8%.
- Score 7 represented approximately 21.9%.
- Score 9 represented approximately 12.4%.
- Score 6 represented approximately 12.9%.

**Interpretation:** Job satisfaction scores were concentrated around 7 and 8, indicating that these were the most frequently reported satisfaction levels among respondents with recorded scores.

### 4.5 Programming Language Analysis

Compared programming languages respondents currently work with against languages they want to work with.

Variables:

- `LanguageHaveWorkedWith`
- `LanguageWantToWorkWith`

The analysis included:

- Splitting multiple language selections.
- Calculating language frequencies.
- Comparing current usage against future preferences.
- Visualizing the top 10 programming languages using grouped bar charts.

**Top 10 programming language comparison:**

| Programming Language | Currently Worked With | Want to Work With |
| -------------------- | --------------------- | ----------------- |

| JavaScript | 37,492 | 23,774 |
| HTML/CSS | 31,816 | 20,721 |
| Python | 30,719 | 25,047 |
| SQL | 30,682 | 22,400 |
| TypeScript | 23,150 | 20,239 |
| Bash/Shell | 20,412 | 13,744 |
| Java | 18,239 | 10,668 |
| C# | 16,318 | 12,921 |
| C++ | 13,827 | 10,873 |
| C | 12,184 | 8,275 |

**Interpretation:**

- JavaScript had the highest current usage.
- Python had the highest future-work preference among the top 10.
- Python and SQL showed strong interest relative to their current usage.
- The comparison provides insights into developer technology preferences.

### 4.6 Remote Work Trends

Analyzed remote work arrangements across the top 10 countries.

Variable:

```python
RemoteWork
```

Cross-tabulation:

```python
remote_summary = pd.crosstab(
    remote_data['Country'],
    remote_data['RemoteWork']
)
```

Created a heatmap to compare:

- Hybrid working.
- In-person working.
- Remote working.
- Unreported working arrangements.

**Important observations:**

- The United States had a substantial number of remote and hybrid workers.
- Germany also showed significant remote and hybrid participation.
- India had comparatively balanced hybrid and in-person responses.
- Ukraine showed a strong remote-work representation among the selected countries.

### 4.7 Employment vs Education Analysis

Examined the relationship between employment status and educational qualifications.

Variables:

- `Employment`
- `EdLevel`

Used:

```python
pd.crosstab(
    employment_data['EdLevel'],
    employment_data['Employment']
)
```

To handle multiple employment selections, the employment responses were split and expanded using Pandas `explode()`.

Created a stacked bar chart to visualize employment categories across education levels.

**Key finding:** Bachelor's and master's degree holders represented substantial respondent groups, with full-time employment being a prominent category.

**Learning outcome:** Developed practical skills in categorical data transformation, cross-tabulation and comparative visualization.

### 4.8 Exporting the Analyzed Dataset

Saved the processed dataset for further use.

```python
output_path = '../data/cleaned_analyzed_dataset.csv'

df_eda.to_csv(output_path, index=False)
```

**Output:** `cleaned_analyzed_dataset.csv`

---

## Lab 13 – Finding How the Data Is Distributed

**Focus:** Examining distributions of important variables and understanding the structure and characteristics of survey responses.

### 4.9 Dataset Loading and Examination

Loaded the Stack Overflow survey dataset and examined its structure.

```python
df = pd.read_csv(file_url)

print(df.shape)
df.info()
df.describe(include='all')
```

Initial dataset:

- Rows: 65,437
- Columns: 114

### 4.10 Distribution Analysis

Investigated how survey responses were distributed across important variables.

Key analytical activities included:

- Examining numerical and categorical variables.
- Identifying missing values.
- Calculating frequency distributions.
- Understanding the spread of job satisfaction scores.
- Comparing professional coding experience.
- Investigating employment and remote work patterns.

### 4.11 Statistical and Visualization Techniques

| Technique | Analytical purpose |
| --------- | ------------------ |

| `value_counts()` | Frequency distribution |
| `describe()` | Descriptive statistics |
| `histplot()` | Numerical distribution |
| `countplot()` | Categorical distribution |
| Pie chart | Proportional distribution |
| Grouped bar chart | Comparing categories |
| Heatmap | Visualizing cross-tabulated data |

**Learning outcome:** Improved the ability to select appropriate analytical and visualization techniques based on variable types and analytical objectives.

---

## Lab 14 – Finding Outliers

**Focus:** Identifying unusual observations, analyzing extreme compensation values and understanding their influence on statistical results.

### 4.12 Industry Distribution Analysis

Analyzed respondent distribution across different industries.

Variable:

```python
Industry
```

Used:

```python
df['Industry'].value_counts().head(10)
```

**Top 10 industries:**

| Industry | Respondents |
| -------- | ----------- |

| Software Development | 11,918 |
| Other | 3,077 |
| Fintech | 1,641 |
| Internet, Telecom or Information Services | 1,629 |
| Banking/Financial Services | 1,371 |
| Healthcare | 1,277 |
| Manufacturing | 1,265 |
| Retail and Consumer Services | 1,264 |
| Government | 962 |
| Media & Advertising Services | 894 |

**Interpretation:** Software Development had a substantially higher respondent count than the other listed industries.

### 4.13 High Compensation Outlier Detection

Analyzed the `ConvertedCompYearly` column to identify extremely high annual compensation values.

Calculated:

- Mean
- Median
- Standard deviation

Used the three-standard-deviation method:

\[
Upper\ Threshold = Mean + 3 \times SD
\]

**Statistical results:**

| Measure | Value |
| ------- | ----- |

| Mean | 86,155.29 |
| Median | 65,000.00 |
| Standard Deviation | 186,756.97 |
| Upper Outlier Threshold | 646,426.21 |
| High Compensation Outliers | 89 |

**Interpretation:** The mean was considerably higher than the median, indicating the influence of extremely high compensation observations.

### 4.14 IQR Method for Outlier Detection

Applied the Interquartile Range (IQR) method to identify compensation outliers.

**Formula:**

\[
IQR = Q3 - Q1
\]

\[
Lower\ Bound = Q1 - 1.5(IQR)
\]

\[
Upper\ Bound = Q3 + 1.5(IQR)
\]

**Results:**

| Statistical Measure | Value |
| ------------------- | ----- |

| Q1 (25th percentile) | 32,712.00 |
| Q3 (75th percentile) | 107,971.50 |
| IQR | 75,259.50 |
| Lower Bound | -80,177.25 |
| Upper Bound | 220,860.75 |
| Number of IQR Outliers | 978 |

The negative lower bound is a mathematical result of the IQR calculation. Since compensation cannot normally be negative, the practical lower boundary for valid compensation is zero.

### 4.15 Outlier Visualization

Created a box plot to identify and visualize compensation outliers.

```python
sns.boxplot(x=compensation)

plt.title('Annual Compensation Distribution - IQR Outlier Detection')
plt.xlabel('Converted Annual Compensation')
plt.show()
```

**Interpretation:** The box plot revealed a highly right-skewed compensation distribution with numerous extreme high-value observations.

### 4.16 Creating a Refined Dataset

Created a new DataFrame by removing observations outside the calculated IQR bounds.

```python
df_cleaned = df[
    (df['ConvertedCompYearly'] >= lower_bound) &
    (df['ConvertedCompYearly'] <= upper_bound) |
    (df['ConvertedCompYearly'].isna())
].copy()
```

**Important validation results:**

| Measure | Result |
| ------- | ------ |

| Original dataset rows | 65,437 |
| Refined dataset rows | 64,459 |
| Rows removed | 978 |
| Missing compensation values retained | 42,002 |
| Remaining compensation outliers | 0 |

**Important analytical decision:** Missing compensation values were retained instead of deleting those respondents. This preserved the remaining survey information for other analyses.

### 4.17 Age Transformation and Correlation

Transformed age categories into approximate numerical values to support numerical correlation analysis.

Example:

```python
age_mapping = {
    'Under 18 years old': 15,
    '18-24 years old': 21,
    '25-34 years old': 29.5,
    '35-44 years old': 39.5,
    '45-54 years old': 49.5
}

df['AgeNumeric'] = df['Age'].map(age_mapping)
```

Calculated correlations between age and numerical variables.

**Important findings:**

| Variable | Correlation with Age |
| -------- | -------------------- |

| WorkExp | 0.849080 |
| ConvertedCompYearly | 0.369924 |
| JobSat | 0.068153 |
| CompTotal | -0.002726 |

**Interpretation:**

- Age and professional work experience had a strong positive correlation.
- Age and annual compensation had a moderate positive correlation.
- Age and job satisfaction had a very weak positive correlation.

**Learning outcome:** Developed practical knowledge of outlier detection, statistical thresholds, data refinement and correlation analysis.

---

## Lab 15 – Finding Correlation

**Focus:** Understanding relationships between compensation, professional experience and job satisfaction through correlation analysis and visualization.

### 4.18 Compensation Distribution Analysis

Examined the distribution of annual compensation using:

```python
df['ConvertedCompYearly'].describe()
```

**Statistical results:**

| Measure | Value |
| ------- | ----- |

| Count | 23,435 |
| Mean | 86,155.29 |
| Standard Deviation | 186,757.00 |
| Minimum | 1 |
| 25th Percentile | 32,712 |
| Median | 65,000 |
| 75th Percentile | 107,971.50 |
| Maximum | 16,256,600 |

Created histograms and distribution plots to examine compensation spread.

A further visualization focused on values up to the 99th percentile to make the main compensation distribution easier to interpret.

**Interpretation:** Annual compensation was strongly right-skewed. Most observations were concentrated in the lower compensation ranges, with a long tail of high-value observations.

### 4.19 Median Compensation for Full-Time Employees

Filtered the dataset to calculate the median compensation for full-time employees.

```python
full_time_data = df[
    df['Employment'] == 'Employed, full-time'
]

median_compensation = (
    full_time_data['ConvertedCompYearly'].median()
)
```

**Results:**

| Measure | Value |
| ------- | ----- |

| Full-time employees with compensation data | 17,586 |
| Median annual compensation | 69,814 |

**Interpretation:** The median compensation of full-time employees was 69,814 in the dataset's converted compensation units.

### 4.20 Compensation Distribution by Country

Analyzed compensation differences across countries using box plots.

Selected countries included:

- France
- United States of America
- United Kingdom of Great Britain and Northern Ireland
- Brazil
- Germany
- Ukraine
- Canada
- India
- Netherlands
- Poland

**Observations:**

- Compensation distributions varied considerably between countries.
- The United States showed a higher central compensation level among the selected countries.
- Brazil and India showed comparatively lower median compensation levels.
- Several countries contained extreme high-compensation observations.
- Compensation variation was not uniform across countries.

**Learning outcome:** Understood how geographical comparisons can reveal differences in compensation levels and distribution patterns.

### 4.21 Removing Compensation Outliers

Created a refined dataset by removing compensation observations outside the IQR boundaries.

**Validation results:**

| Measure | Result |
| ------- | ------ |

| Original dataset | 65,437 |
| Refined dataset | 64,459 |
| Rows removed | 978 |
| Remaining compensation outliers | 0 |
| Missing compensation values | 42,002 |

The refined dataset was used for subsequent correlation analysis.

### 4.22 Correlation Analysis

Investigated the relationships between three important numerical variables:

- `ConvertedCompYearly`
- `WorkExp`
- `JobSatPoints_1`

Used:

```python
correlation_matrix = df[
    [
        'ConvertedCompYearly',
        'WorkExp',
        'JobSatPoints_1'
    ]
].corr()

print(correlation_matrix)
```

**Correlation results:**

| Variable Pair | Correlation |
| ------------- | ----------- |

| Compensation vs Work Experience | 0.408438 |
| Compensation vs Job Satisfaction | -0.058170 |
| Work Experience vs Job Satisfaction | -0.028027 |

### 4.23 Correlation Interpretation

\*_1. Compensation vs Work Experience: 0.408438_

A moderate positive correlation exists between professional experience and annual compensation.

This indicates that respondents with more professional experience tend to have higher compensation, although experience alone does not explain compensation differences.

_\*2.Compensation vs Job Satisfaction: -0.058170_\*

This represents a very weak negative linear relationship.

The result suggests that annual compensation and the selected job satisfaction measure have almost no linear association in this analysis.

\*_3. Work Experience vs Job Satisfaction: -0.028027_

This represents an extremely weak negative linear relationship.

There is no meaningful linear association between these two variables based on the calculated coefficient.

**Important:** Correlation does not establish causation. A correlation coefficient describes the strength and direction of a linear relationship, not a cause-and-effect relationship.

### 4.24 Correlation Heatmap

Created a heatmap to visualize the correlation matrix.

```python
plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap='coolwarm',
    fmt='.2f',
    linewidths=0.5
)

plt.title('Correlation Between Compensation, Work Experience and Job Satisfaction')

plt.tight_layout()
plt.show()
```

**Learning outcome:** Developed the ability to calculate, visualize and interpret relationships between numerical variables.

### 4.25 Scatter Plot Analysis

Created scatter plots to investigate relationships between:

1. Annual Compensation and Work Experience.
2. Annual Compensation and Job Satisfaction.

```python
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

sns.scatterplot(
    data=df,
    x='WorkExp',
    y='ConvertedCompYearly',
    ax=axes[0]
)

sns.scatterplot(
    data=df,
    x='JobSatPoints_1',
    y='ConvertedCompYearly',
    ax=axes[1]
)

axes[0].set_title('Compensation vs Work Experience')
axes[1].set_title('Compensation vs Job Satisfaction')

plt.tight_layout()
plt.show()
```

**Interpretation:**

- Compensation showed a positive but dispersed relationship with work experience.
- Compensation and job satisfaction showed no strong visible linear relationship.
- Significant variation in compensation existed among respondents with similar experience levels.

---

## 5. Key Python and Statistical Functions

The following functions and methods were practiced throughout Labs 12–15.

| Function / Method | Purpose |
| ----------------- | ------- |

| `pd.read_csv()` | Load CSV data |
| `df.head()` | Display initial records |
| `df.shape` | Identify rows and columns |
| `df.info()` | Examine dataset structure |
| `df.describe()` | Generate descriptive statistics |
| `df.isnull().sum()` | Count missing values |
| `df.value_counts()` | Calculate category frequencies |
| `pd.crosstab()` | Create cross-tabulations |
| `df.explode()` | Expand list-like values into rows |
| `df.median()` | Calculate median |
| `df.mean()` | Calculate mean |
| `df.std()` | Calculate standard deviation |
| `df.quantile()` | Calculate percentiles |
| `df.corr()` | Calculate correlation |
| `df.skew()` | Calculate distribution skewness |
| `sns.histplot()` | Plot numerical distributions |
| `sns.countplot()` | Plot categorical frequencies |
| `sns.boxplot()` | Visualize outliers |
| `sns.heatmap()` | Visualize matrices and relationships |
| `sns.scatterplot()` | Examine relationships between numerical variables |
| `plt.pie()` | Create pie charts |
| `plt.bar()` | Create bar charts |
| `to_csv()` | Export datasets |

---

## 6. Statistical Concepts Covered

### 6.1 Measures of Central Tendency

\*_Mean_

\[
Mean = \frac{\sum x_i}{n}
\]

**Median:** The middle value of an ordered dataset.

**Mode:** The most frequently occurring value.

### 6.2 Measures of Dispersion

\*_Standard Deviation_

Measures the spread of observations around the mean.

\*_Interquartile Range_

\[
IQR = Q3-Q1
\]

Measures the spread of the middle 50% of observations.

### 6.3 Outlier Detection

The IQR method identifies potential outliers using:

\[
Lower = Q1 - 1.5(IQR)
\]

\[
Upper = Q3 + 1.5(IQR)
\]

Observations outside these boundaries are classified as potential outliers.

### 6.4 Correlation

Pearson correlation coefficient:

\[
-1 \leq r \leq +1
\]

| Correlation | Interpretation |
| ----------- | -------------- |

| +1 | Perfect positive correlation |
| 0 to +1 | Positive correlation |
| 0 | No linear correlation |
| -1 to 0 | Negative correlation |
| -1 | Perfect negative correlation |

---

## 7. Important Analytical Findings

The following findings summarize the practical work completed throughout this module.

| Analytical Area | Key Finding |
| --------------- | ----------- |

| Dataset structure | 65,437 records and 114 columns |
| Job satisfaction | Scores 7 and 8 were the most frequent |
| Programming languages | JavaScript had the highest current usage among the top 10 |
| Future language preference | Python ranked highest among the top 10 |
| Remote work | Remote and hybrid arrangements were prominent in several countries |
| Employment | Full-time employment was a major employment category |
| Industry | Software Development was the largest listed industry |
| Compensation mean | 86,155.29 |
| Compensation median | 65,000 |
| IQR outliers | 978 |
| Full-time median compensation | 69,814 |
| Age vs WorkExp | 0.849080 correlation |
| Compensation vs WorkExp | 0.408438 correlation |
| Compensation vs Job Satisfaction | -0.058170 correlation |

---

## 8. Skills Developed

By completing this module, the following practical skills were developed.

### Python and Pandas

- Loading and examining datasets.
- Selecting and transforming columns.
- Handling missing values.
- Splitting multiple categorical selections.
- Performing frequency analysis.
- Creating cross-tabulations.
- Filtering and refining DataFrames.
- Exporting processed datasets.

### Statistics

- Descriptive statistical analysis.
- Mean, median and standard deviation.
- Percentiles and quartiles.
- Interquartile Range.
- Outlier detection.
- Distribution skewness.
- Correlation analysis.

### Data Visualization

- Pie charts.
- Histograms.
- Bar charts.
- Grouped bar charts.
- Stacked bar charts.
- Box plots.
- Heatmaps.
- Scatter plots.

### Analytical Thinking

- Identifying meaningful patterns.
- Comparing categories and distributions.
- Understanding compensation differences.
- Evaluating statistical relationships.
- Interpreting analytical findings.
- Communicating insights using visualizations.

---

## 9. Repository Structure

The Module 03 workspace is organized into separate laboratory folders.

```text
Module_03_Exploratory_Data_Analysis/
│
├── README.md
│
├── data/
│   ├── cleaned_analyzed_dataset.csv
│   ├── lab13_cleaned_dataset.csv
│   └── .gitkeep
│
├── Lab_12_Exploratory_Data_Analysis/
│   └── Lab_12_Exploratory_Data_Analysis.ipynb
│
├── Lab_13_Finding_How_The_Data_Is_Distributed/
│   └── Lab_13_Finding_How_The_Data_Is_Distributed.ipynb
│
├── Lab_14_Finding_Outliers/
│   └── Lab_14_Finding_Outliers.ipynb
│
└── Lab_15_Finding_Correlation/
    └── Lab_15_Finding_Correlation.ipynb
```

_Note: The structure above represents the intended organization. Retain the actual notebook and folder names used in the local repository._

---

## 10. Data Management and GitHub Considerations

The dataset and processed CSV files may be large.

To maintain an organized GitHub repository:

- Keep notebook files and documentation under version control.
- Maintain large raw and processed datasets locally where appropriate.
- Use `.gitignore` to exclude large CSV files when required.
- Keep `.gitkeep` files to preserve empty data directories.
- Avoid uploading unnecessary duplicate datasets.
- Preserve analytical code and documented results for future reference.

Example `.gitignore` entries:

```gitignore
# Large datasets
Module_03_Exploratory_Data_Analysis/data/*.csv

# Python cache
__pycache__/
*.pyc

# Virtual environment
.venv/
venv/

# Jupyter checkpoints
.ipynb_checkpoints/
```

---

## 11. Overall Learning Outcome

Completing Module 03 provided practical experience in the complete exploratory data analysis process.

The work progressed from examining dataset structure and distributions to investigating missing values, analyzing categorical variables, detecting compensation outliers and understanding relationships between numerical variables.

The four laboratories demonstrated how Python, Pandas, Matplotlib and Seaborn can be combined with statistical methods to transform raw survey data into meaningful analytical insights.

**The most important takeaway:** EDA is not simply about generating charts or calculating statistical values. It is about asking relevant analytical questions, selecting appropriate methods, validating results and interpreting what the data actually reveals.

---

## 12. Module Status

| Laboratory | Topic | Status |
| ---------- | ----- | ------ |

| Lab 12 | Exploratory Data Analysis | Completed |
| Lab 13 | Finding How the Data Is Distributed | Completed |
| Lab 14 | Finding Outliers | Completed |
| Lab 15 | Finding Correlation | Completed |

\*_Module 03 – Exploratory Data Analysis: COMPLETED_

---

## Learning Progression

This module establishes the analytical foundation for subsequent stages of the IBM Data Analyst Capstone Project.

\*_Data Collection → Data Wrangling → Exploratory Data Analysis → Data Visualization → Dashboard Development → Final Presentation_

The practical knowledge developed here provides a foundation for more advanced analytical work, business intelligence reporting and data-driven decision-making.

---

**Project:** IBM Data Analyst Professional Certificate  
**Course:** Course 09 – Data Analyst Capstone Project  
**Module:** Module 03 – Exploratory Data Analysis  
**Laboratories:** Lab 12–Lab 15  
**Tools:** Python | Pandas | NumPy | Matplotlib | Seaborn | Jupyter Notebook  
**Repository:** [IBM_DAPC](https://github.com/charly-varghese/IBM_DAPC)

_This module is part of a structured practical learning and portfolio-development project._
