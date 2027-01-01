# Module 04 – Data Visualization (Labs 16–24)

**Course:** IBM Data Analyst Professional Certificate  
**Dataset:** Stack Overflow Developer Survey  
**Tools:** Python, Pandas, Matplotlib, Jupyter Notebook, SQLite

## 1. Module Overview

This module focuses on exploring data and communicating analytical findings through visualizations.

### Learning Objectives

- Understand different types of data visualization.
- Select appropriate charts based on data types.
- Visualize numerical and categorical data.
- Compare groups and identify trends.
- Analyze distributions and relationships.
- Interpret charts and communicate findings.

## 2. Dataset Exploration

**Initial dataset dimensions:** 65,437 rows × 114 columns.

Important columns:

| Column | Description |
| ------ | ----------- |

| Age | Respondent age group |
| Country | Respondent country |
| MainBranch | Professional role |
| Employment | Employment category |
| RemoteWork | Work arrangement |
| ConvertedCompYearly | Annual compensation |
| YearsCodePro | Professional coding experience |
| WorkExp | Overall work experience |
| JobSat | Job satisfaction |
| LanguageHaveWorkedWith | Programming languages used |
| LanguageWantToWorkWith | Desired programming languages |
| DatabaseHaveWorkedWith | Databases used |
| DatabaseWantToWorkWith | Desired databases |

## 3. Visualization Topics – Labs 16–22

### A. Dataset Loading and Exploration

- Loading CSV files using Pandas.
- Exploring DataFrames using `head()`, `shape()` and `info()`.
- Creating SQLite databases.
- Writing DataFrames into SQL tables.
- Retrieving data using SQL queries.
- Grouping and counting records.

### B. Histograms

**Purpose:** Understand the distribution of numerical data.

Important concepts:
Frequency distribution.
Bins and bin size.
Skewness.
Outliers.
Percentiles.

Example:

```python
plt.hist(df["ConvertedCompYearly"].dropna(), bins=30)
plt.title("Annual Compensation Distribution")
plt.xlabel("Annual Compensation")
plt.ylabel("Frequency")
plt.show()
```

### C. Box Plots

**Purpose:** Understand data spread and identify potential outliers.

Important concepts:
Minimum and maximum.
First quartile (Q1).
Median (Q2).
Third quartile (Q3).
Interquartile range (IQR).

Formula:

`IQR = Q3 - Q1`

### D. Scatter Plots

**Purpose:** Examine relationships between two numerical variables.

Example:
Age vs Annual Compensation.

Important concepts:
Positive relationship.
Negative relationship.
Correlation.
Clusters.
Outliers.

### E. Bubble Plots

**Purpose:** Visualize three variables simultaneously.

Example:
X-axis: Annual Compensation.
Y-axis: Job Satisfaction.
Bubble size: Age.

Important parameter: `s` controls bubble size.

### F. Pie Charts

**Purpose:** Show category proportions as parts of a whole.

Practical examples:
Top five databases respondents want to learn.
Top five AI development tools.

Important parameters:
`labels`
`autopct`
`startangle`
`explode`

### G. Stacked Charts

**Purpose:** Compare category composition across groups.

Topics covered:
Database preferences by age group.
Employment type by job satisfaction.
Programming language preferences by age.
Technology platform preferences by employment type.

Important concepts:
`pd.crosstab()`
Frequency tables.
Percentage calculations.
Stacked bar charts.
100% stacked charts.

Example:

```python
table = pd.crosstab(df["Age"], df["Employment"])

percentage_table = (
    table.div(table.sum(axis=1), axis=0) * 100
)

percentage_table.plot(kind="bar", stacked=True)
plt.show()
```

## 4. Lab 23 – Line Charts

**Purpose:** Show trends across time or ordered categories.

### Topics Practised

1. Median annual compensation by age group.
2. Median compensation for age groups 25–34 and 35–44.
3. Job satisfaction by professional coding experience.
4. Compensation and job satisfaction by overall work experience.

Important Python functions:

- `plt.plot()`
- `plt.xlabel()`
- `plt.ylabel()`
- `plt.title()`
- `plt.legend()`
- `plt.grid()`

Example:

```python
plt.plot(x_values, y_values, marker="o")
plt.title("Trend Analysis")
plt.xlabel("Category")
plt.ylabel("Value")
plt.grid(True)
plt.show()
```

### Important Learning

`YearsCodePro` represents professional coding experience.

`WorkExp` represents overall work experience.

These two variables should not be confused.

## 5. Lab 24 – Bar Charts

**Purpose:** Compare values across different categories.

### Topics_Practised

1. Distribution of respondents by `MainBranch`.
2. Top five desired programming languages.
3. Median job satisfaction by age group.
4. Top ten databases respondents have worked with.
5. Median annual compensation by age group.
6. Respondent distribution by country.

Important chart types:

- Vertical bar chart.
- Horizontal bar chart.
- Grouped bar chart.
- Stacked bar chart.

Important functions:

- `plt.bar()`
- `plt.barh()`
- `value_counts()`
- `sort_values()`
- `groupby()`
- `median()`

Example:

```python
counts = df["MainBranch"].value_counts()

counts.sort_values().plot(kind="barh")

plt.title("Respondents by Professional Role")
plt.xlabel("Number of Respondents")
plt.ylabel("Professional Role")
plt.tight_layout()
plt.show()
```

## 6. Important Python Functions

| Function | Purpose |
| -------- | ------- |

| `head()` | View first records |
| `shape` | Dataset dimensions |
| `info()` | Column and data type information |
| `describe()` | Statistical summary |
| `dropna()` | Remove missing values |
| `fillna()` | Replace missing values |
| `value_counts()` | Count categories |
| `groupby()` | Group data |
| `median()` | Calculate median |
| `mean()` | Calculate average |
| `pd.crosstab()` | Create frequency tables |
| `pd.to_numeric()` | Convert to numerical data |
| `str.split()` | Split text values |
| `explode()` | Expand list values |
| `sort_values()` | Sort data |

## 7. Troubleshooting

### KeyError

Cause: Incorrect column name or missing derived column.

```python
print(df.columns.tolist())
```

### Duplicate Labels Error

Error:

`ValueError: cannot reindex on an axis with duplicate labels`

Check:

```python
print(df.columns.duplicated().sum())
print(df.index.duplicated().sum())
```

Inspect duplicates before removing any columns.

### Chart Labels Overlapping

Solutions:
Increase figure size.
Rotate X-axis labels.
Use horizontal bar charts.
Apply `plt.tight_layout()`.

### Outliers Affecting Visualization

- Inspect percentiles.
- Use a separate filtered visualization.
- Preserve the original dataset.
- Explain any filtering.

## 8. Chart Selection – Quick Reference

| Objective | Chart |
| --------- | ----- |

| Numerical distribution | Histogram |
| Median and outliers | Box Plot |
| Relationship between two variables | Scatter Plot |
| Three-variable visualization | Bubble Plot |
| Parts of a whole | Pie Chart |
| Composition across groups | Stacked Chart |
| Trend analysis | Line Chart |
| Category comparison | Bar Chart |

## 9. Key Learning Outcomes

After completing Module 04, I can:

- Prepare data for visualization.
- Create charts using Matplotlib and Pandas.
- Analyze numerical distributions.
- Identify potential outliers.
- Explore relationships between variables.
- Compare categorical groups.
- Calculate group-wise statistics.
- Interpret charts and communicate findings.
- Troubleshoot common visualization errors.

## 10. Module Completion Checklist

- [x] Dataset exploration.
- [x] Histogram.
- [x] Box Plot.
- [x] Scatter Plot.
- [x] Bubble Plot.
- [x] Pie Chart.
- [x] Stacked Charts.
- [x] Line Charts.
- [x] Bar Charts.
- [x] Python visualization functions.
- [x] Troubleshooting and interpretation.
- [ ] Final notebook verification.
- [ ] GitHub commit and push.

## 11. Final Summary

Module 04 developed practical skills in Python Data Visualization using the Stack Overflow Developer Survey dataset.

The major learning is to select the correct visualization based on the analytical question, prepare the data correctly, create meaningful charts and interpret the results accurately.

**End of Module 04 – Data Visualization.**
