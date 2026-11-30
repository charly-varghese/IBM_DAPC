# IBM Data Analyst Professional Certificate

## Course 07 – Data Analysis with Python

## Consolidated Theory Study Notes

---

## 1. Course Overview

Data Analysis with Python introduces the use of Python programming and its libraries to analyse, understand, visualise and interpret data.

The course explains how raw data is imported, cleaned, explored and transformed into meaningful information. It also introduces statistical analysis and machine learning techniques, particularly regression models.

Python provides a flexible environment for data analysis because it combines programming capabilities with powerful libraries such as Pandas, NumPy, Matplotlib, Seaborn and Scikit-learn.

## Learning Objectives

After studying the available course theory, learners should understand:

- How to import datasets into Python.
- How to inspect and understand data structures.
- How to identify and handle missing data.
- How to clean and transform datasets.
- How to perform Exploratory Data Analysis.
- How to use descriptive statistics.
- How to visualise relationships between variables.
- How to understand correlation.
- How to develop regression models.
- How to evaluate model performance.
- How to use Python database connectivity concepts.

## Course Modules

| Module | Topic |
| ------ | ----- |

| 01 | Importing Data Sets |
| 02 | Data Wrangling |
| 03 | Exploratory Data Analysis |
| 04 | Model Development |
| 05 | Model Evaluation and Refinement |
| 06 | Final Assignment |

## Tools and Technologies

| Tool / Library | Purpose |
| -------------- | ------- |

| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Scikit-learn | Machine learning |
| Jupyter Notebook | Interactive Python environment |
| SQL | Database querying |
| DB-API | Python database connectivity |

---

## 2. Module 01 – Importing Data Sets

## 2.1 Module Overview

Data analysis begins with importing data from different sources.

Before analysing data, we must understand where the data comes from, how it is structured and how Python can access it.

Python supports different data sources, including:

- CSV files
- Excel files
- Databases
- Web-based data sources
- Other structured file formats

The course introduces the process of importing datasets into Python using Pandas.

The Automobile dataset is used in the theory examples to explain data importing and initial data inspection.

## 2.2 What is a Dataset?

A dataset is a collection of related information organised into rows and columns.

Example:

| Make | Fuel Type | Engine Size | Price |
| ---- | --------- | ----------: | ----: |

| Toyota | Gas | 130 | 15000 |
| Honda | Gas | 150 | 18000 |
| BMW | Gas | 200 | 35000 |

Each row represents an observation.

Each column represents a variable or feature.

## 2.3 Important Terminology

\*_Observation_

An individual record in a dataset. Usually represented by a row.

\*_Variable_

A characteristic or attribute being measured. Usually represented by a column.

\*_Data Type_

Describes the kind of information stored in a variable.

Examples:

- Integer
- Float
- String
- Boolean
- Date

\*_DataFrame_

A two-dimensional Pandas structure containing rows and columns.

\*_Header_

The row containing column names.

\*_Index_

The identifier used to locate rows in a DataFrame.

## 2.4 Importing Python Libraries

Python libraries contain reusable functions and tools.

Pandas is the primary library introduced for handling structured datasets.

```python
import pandas as pd
import numpy as np
```

Explanation:

- `pandas` is imported using the alias `pd`.
- `numpy` is imported using the alias `np`.

These aliases are commonly used throughout Python data analysis.

## 2.5 Importing a CSV Dataset

CSV stands for Comma-Separated Values.

It is a widely used format for storing tabular data.

```python
df = pd.read_csv("automobile.csv")
```

Explanation:

- `read_csv()` reads a CSV file.
- The imported information is stored in a Pandas DataFrame.
- `df` is the variable representing the DataFrame.

### Understanding the Header Parameter

Some CSV files contain column names in the first row.

Other files do not contain headers.

When a file does not contain column names, we can use:

```python
df = pd.read_csv("automobile.csv", header=None)
```

`header=None` tells Pandas not to treat the first row as column names.

## 2.6 Understanding Data Inspection

After importing a dataset, the next step is to inspect its structure.

Important operations:

### Display the First Rows

```python
df.head()
```

Displays the first five rows by default.

### Display the Last Rows

```python
df.tail()
```

Displays the last five rows by default.

### Display Column Data Types

```python
df.dtypes
```

Displays the data type of each column.

### Generate Descriptive Statistics

```python
df.describe()
```

Provides descriptive statistics for numerical columns.

### Display Dataset Information

```python
df.info()
```

Provides structural information such as:

- Number of entries
- Column names
- Non-null counts
- Data types
- Memory usage

**Important distinction:**

- `head()` displays the first rows.
- `tail()` displays the last rows.
- `info()` displays structural information.
- `dtypes` displays column data types.

## 2.7 Understanding Descriptive Statistics

Descriptive statistics summarise the characteristics of numerical data.

Important statistical terms:

| Statistic | Explanation |
| --------- | ----------- |

| Count | Number of available observations |
| Mean | Arithmetic average |
| Standard Deviation | Measure of data spread |
| Minimum | Smallest value |
| 25% | First quartile |
| 50% | Median |
| 75% | Third quartile |
| Maximum | Largest value |

### Mean

The mean represents the average of a dataset.

Formula:

Mean = Sum of all observations / Number of observations

### Median

The median is the middle value when observations are arranged in ascending or descending order.

### Standard Deviation

Standard deviation measures how far observations typically spread around the mean.

A higher standard deviation indicates greater variability.

## 2.8 Accessing Databases Using Python

The course also introduces database connectivity.

Databases are important because large datasets are frequently stored in relational database management systems.

Python can communicate with databases through APIs.

### What is an API?

API stands for Application Programming Interface.

An API is a collection of functions that allows one software application to communicate with another system or service.

### SQL API

A SQL API provides functions that allow an application to communicate with a Database Management System (DBMS).

The application sends SQL statements through API calls and receives query results and status information.

### Python DB-API

DB-API is a standard Python interface for accessing relational databases.

It allows developers to use a consistent programming approach across different database systems.

### Main DB-API Concepts

\*_1. Connection Object_

Establishes a connection between Python and the database.

It is also used to manage database transactions.

\*_2. Cursor Object_

Used to execute SQL statements and retrieve query results.

\*_3. Commit_

Saves pending database transactions.

\*_4. Rollback_

Reverses pending transactions.

\*_5. Close_

Closes the database connection and releases resources.

### Database Access Workflow

1. Import the database module.
2. Establish a database connection.
3. Create a cursor object.
4. Execute SQL queries.
5. Retrieve query results.
6. Commit or roll back transactions when required.
7. Close the database connection.

### Conceptual Python Example

```python
# Import the database module
import sqlite3

# Establish database connection
connection = sqlite3.connect("company.db")

# Create cursor
cursor = connection.cursor()

# Execute SQL query
cursor.execute("SELECT * FROM employees")

# Retrieve results
results = cursor.fetchall()

# Display results
print(results)

# Close connection
connection.close()
```

This is an illustrative SQLite example of the DB-API workflow.

## 2.9 Important Functions Reference

| Function | Purpose |
| -------- | ------- |

| `pd.read_csv()` | Import CSV data |
| `head()` | Display first rows |
| `tail()` | Display last rows |
| `dtypes` | Inspect column types |
| `describe()` | Generate descriptive statistics |
| `info()` | Inspect DataFrame structure |
| `connect()` | Establish database connection |
| `cursor()` | Create database cursor |
| `execute()` | Execute SQL statement |
| `fetchall()` | Retrieve all query results |
| `commit()` | Save transaction |
| `rollback()` | Reverse transaction |
| `close()` | Release connection resources |

## 2.10 Key Takeaways

- Data importing is the first stage of data analysis.
- Pandas is used to import and manage structured data.
- A DataFrame represents tabular data.
- `read_csv()` imports CSV files.
- `head()` and `tail()` help inspect records.
- `dtypes` identifies column data types.
- `describe()` summarises numerical information.
- DB-API provides a standard approach for Python database connectivity.
- Database connections should be closed after use.

## 2.11 Assessment Preparation

1. What is a DataFrame?
2. What is the difference between an observation and a variable?
3. What is the purpose of Pandas?
4. What does `read_csv()` do?
5. What is the purpose of `header=None`?
6. What is the difference between `head()` and `tail()`?
7. What information does `describe()` provide?
8. What is the difference between `info()` and `dtypes`?
9. What is an API?
10. What is DB-API?
11. What is the purpose of a connection object?
12. What is the purpose of a cursor object?
13. What is the difference between commit and rollback?
14. Why should database connections be closed?

---

## 3. Module 02 – Data Wrangling

## 3.1 Module Overview

Data Wrangling is the process of converting raw data into a clean and usable format.

Real-world data is rarely ready for analysis.

It may contain:

- Missing values
- Incorrect data types
- Inconsistent formats
- Duplicate records
- Unnecessary columns
- Different measurement units
- Categorical information requiring transformation

Data Wrangling prepares the dataset for Exploratory Data Analysis and modelling.

## 3.2 What is Data Preprocessing?

Data preprocessing is the process of preparing raw data before analysis or machine learning.

It includes:

1. Data cleaning
2. Data formatting
3. Data normalisation
4. Data transformation
5. Feature encoding

Good preprocessing improves data quality and helps analytical models work correctly.

## 3.3 Missing Values

Missing values occur when information is unavailable for a particular observation.

Common representations include:

- NaN
- None
- Blank cells
- Null values

Missing data can affect statistical calculations and machine learning models.

### Methods of Handling Missing Values

\*_1. Check Missing Values_

```python
df.isnull()
```

Identifies missing values.

\*_2. Count Missing Values_

```python
df.isnull().sum()
```

Counts missing values in each column.

\*_3. Remove Missing Records_

```python
df.dropna()
```

Removes rows containing missing values by default.

\*_4. Replace Missing Values_

```python
df.fillna(0)
```

Replaces missing values with zero.

\*_5. Mean Imputation_

Replace missing numerical values with the mean of the available observations.

Mean imputation is suitable only when the mean is an appropriate replacement for the variable and the missing-data pattern supports that choice.

## 3.4 Data Formatting

Data formatting means converting data into a consistent and appropriate format.

Examples:

- Converting strings into numerical values.
- Converting numerical values into the correct data type.
- Standardising date formats.
- Converting measurement units.
- Correcting inconsistent entries.

### Data Type Conversion

The `astype()` function changes a column's data type.

```python
df["column_name"] = df["column_name"].astype(int)
```

This converts the selected column into integer format, provided the values are compatible.

### Unit Conversion

Different datasets may use different measurement units.

For example:

- Miles and kilometres
- Pounds and kilograms
- Fahrenheit and Celsius

Before comparing measurements, they must be converted into a consistent unit.

Example:

```text
Kilometres = Miles × 1.60934
```

## 3.5 Data Normalisation

Normalisation is a technique used to transform numerical variables into a common scale.

Different variables may have very different ranges.

For example:

- Age: 18–70
- Income: 10,000–500,000
- Engine Size: 100–500

Variables with large numerical ranges can dominate certain analytical calculations.

Normalisation helps bring variables into comparable scales.

### Min-Max Normalisation

Min-Max normalisation transforms values into a specified range, commonly 0 to 1.

Formula:

```text
X_normalized = (X - X_min) / (X_max - X_min)
```

### Z-Score Standardisation

Standardisation transforms values based on the mean and standard deviation.

Formula:

```text
Z = (X - Mean) / Standard Deviation
```

A standardised variable generally has:

- Mean approximately equal to 0.
- Standard deviation approximately equal to 1.

**Important distinction:**

Normalisation and standardisation are different scaling techniques.

## 3.6 Data Binning

Binning converts continuous numerical values into discrete categories or groups.

It simplifies numerical data and helps identify patterns.

Example:

Suppose customer ages are grouped into categories.

| Age | Category |
| --: | -------- |

| 18 | Young |
| 32 | Adult |
| 55 | Middle-aged |
| 70 | Senior |

Instead of analysing every individual age, we analyse age groups.

### Why Use Binning?

- Simplifies continuous numerical data.
- Helps identify patterns.
- Makes frequency analysis easier.
- Supports categorical comparisons.

## 3.7 One-Hot Encoding

Machine learning algorithms generally require numerical inputs.

Categorical variables contain labels rather than numerical measurements.

Example:

```text
Fuel Type:
Gas
Diesel
Electric
```

One-Hot Encoding converts categories into separate binary columns.

Example:

| Fuel Type | Gas | Diesel | Electric |
| --------- | --: | -----: | -------: |

| Gas | 1 | 0 | 0 |
| Diesel | 0 | 1 | 0 |
| Electric | 0 | 0 | 1 |

Each category is represented by a separate column.

### Why Use One-Hot Encoding?

- Converts categorical information into numerical format.
- Makes categorical features usable in many machine learning models.
- Avoids treating nominal categories as naturally ordered numerical values.

## 3.8 Important Functions Reference

| Function | Purpose |
| -------- | ------- |

| `isnull()` | Identify missing values |
| `sum()` | Count missing values |
| `dropna()` | Remove missing records |
| `fillna()` | Fill missing values |
| `replace()` | Replace specified values |
| `mean()` | Calculate average |
| `astype()` | Change data type |
| `get_dummies()` | Create dummy variables |
| `cut()` | Divide continuous values into bins |

## 3.9 Data Wrangling Workflow

1. Inspect the dataset.
2. Identify missing values.
3. Examine incorrect data types.
4. Remove or replace missing values appropriately.
5. Convert measurement units if necessary.
6. Apply normalisation or standardisation when required.
7. Group continuous values through binning when appropriate.
8. Encode categorical variables.
9. Validate the transformed dataset.

## 3.10 Key Takeaways

- Data Wrangling prepares raw data for analysis.
- Missing values must be identified and handled appropriately.
- Data formatting ensures consistency.
- `astype()` changes data types.
- Normalisation transforms numerical scales.
- Binning converts continuous data into categories.
- One-Hot Encoding converts categorical variables into binary columns.
- Data preprocessing is an important foundation for machine learning.

## 3.11 Assessment Preparation

1. What is Data Wrangling?
2. What is data preprocessing?
3. What are missing values?
4. What is mean imputation?
5. What is the purpose of `fillna()`?
6. What is the difference between `dropna()` and `fillna()`?
7. What is data formatting?
8. What does `astype()` do?
9. What is normalisation?
10. What is the difference between normalisation and standardisation?
11. What is data binning?
12. What is One-Hot Encoding?
13. Why is categorical encoding necessary?
14. Why is data preprocessing important before machine learning?

---

## 4. Module 03 – Exploratory Data Analysis (EDA)

## 4.1 Module Overview

Exploratory Data Analysis is the process of examining and understanding data before developing statistical or machine learning models.

EDA helps analysts discover:

- Data distributions
- Patterns
- Trends
- Relationships
- Outliers
- Correlations
- Potential data-quality problems

The objective is to understand the dataset and identify meaningful information.

EDA combines descriptive statistics, data visualisation and analytical techniques.

## 4.2 Why is EDA Important?

EDA helps answer questions such as:

- What does the dataset contain?
- Which variables are important?
- Are there missing values?
- Are there unusual observations?
- How are variables distributed?
- Are two variables related?
- Are there patterns that require further investigation?

EDA helps determine which analytical methods may be suitable for the data.

## 4.3 Types of Data Analysis

### Univariate Analysis

Analysis of a single variable.

Example:

Studying the distribution of vehicle prices.

### Bivariate Analysis

Analysis of the relationship between two variables.

Example:

Studying the relationship between engine size and vehicle price.

### Multivariate Analysis

Analysis involving three or more variables.

Example:

Studying how engine size, horsepower, fuel type and vehicle weight jointly relate to price.

## 4.4 Descriptive Statistics

Descriptive statistics summarise the main characteristics of a dataset.

Important measures include:

**Mean:** Average value.

**Median:** Middle value.

**Mode:** Most frequently occurring value.

**Variance:** Average squared deviation from the mean, using the appropriate variance definition.

**Standard Deviation:** Square root of variance.

**Minimum:** Lowest value.

**Maximum:** Highest value.

**Quartiles:** Values dividing ordered observations into four sections.

**Interquartile Range (IQR):**

```text
IQR = Q3 - Q1
```

IQR measures the spread of the middle 50% of observations.

## 4.5 Frequency Distribution

Frequency distribution shows how often each value or category occurs.

Example:

| Vehicle Type | Frequency |
| ------------ | --------: |

| Sedan | 25 |
| SUV | 18 |
| Hatchback | 12 |

Frequency analysis helps understand the distribution of categorical or discrete variables.

### Pandas Function

```python
df["column_name"].value_counts()
```

This counts the occurrences of each unique value.

## 4.6 Grouping Data

Grouping allows analysts to summarise observations according to categories.

Example:

Calculating average vehicle prices for each vehicle type.

```python
df.groupby("vehicle_type")["price"].mean()
```

Grouping helps identify differences between categories.

## 4.7 Pivot Tables

Pivot tables summarise data using multiple categorical dimensions.

They allow analysts to compare numerical measurements across categories.

Example:

```python
pd.pivot_table(
    df,
    values="price",
    index="fuel_type",
    columns="body_style",
    aggfunc="mean"
)
```

This calculates average prices for combinations of fuel type and body style.

## 4.8 Data Visualisation

Data visualisation presents information using graphical representations.

It helps analysts understand patterns that may be difficult to identify from tables alone.

Important visualisation techniques:

### Histogram

Displays the distribution of a numerical variable.

Useful for identifying:

- Distribution shape
- Concentration
- Skewness
- Spread

### Boxplot

Displays:

- Median
- First quartile
- Third quartile
- Interquartile range
- Potential outliers

### Scatter Plot

Displays the relationship between two numerical variables.

Each point represents an observation.

Useful for identifying:

- Positive relationships
- Negative relationships
- Clusters
- Non-linear patterns
- Outliers

### Regression Plot

Displays a scatter plot with a fitted regression line.

Useful for examining the direction of a relationship and its approximate linear trend.

### Heatmap

Uses colours to represent numerical values in a matrix.

A correlation heatmap helps identify relationships between multiple numerical variables.

## 4.9 Correlation Analysis

Correlation measures the strength and direction of association between two variables.

The Pearson correlation coefficient is commonly used to measure linear correlation.

Its value ranges from -1 to +1.

| Correlation | Interpretation |
| ----------- | -------------- |

| +1 | Perfect positive linear correlation |
| Close to +1 | Strong positive linear relationship |
| 0 | No linear correlation |
| Close to -1 | Strong negative linear relationship |
| -1 | Perfect negative linear correlation |

### Positive Correlation

When one variable increases, the other variable tends to increase.

Example:

An increase in engine size may be associated with an increase in vehicle price.

### Negative Correlation

When one variable increases, the other variable tends to decrease.

Example:

An increase in fuel efficiency may be associated with a decrease in fuel consumption.

### No Linear Correlation

There is no meaningful linear relationship between the variables.

However, a non-linear relationship may still exist.

### Important Principle

Correlation does not prove causation.

Two variables may be correlated without one directly causing the other.

## 4.10 Pearson Correlation

Pearson correlation measures the strength and direction of a linear relationship between two numerical variables.

The coefficient is commonly represented by:

```text
r
```

A Pearson correlation coefficient closer to:

- +1 indicates a stronger positive linear relationship.
- -1 indicates a stronger negative linear relationship.
- 0 indicates a weaker linear relationship.

The Pearson correlation coefficient can be calculated using Pandas:

```python
df.corr()
```

The resulting matrix shows pairwise correlations among numerical columns.

## 4.11 Chi-Square Test

The Chi-Square test is a statistical method used to examine relationships between categorical variables.

A common application is the Chi-Square Test of Independence.

It helps determine whether two categorical variables are statistically associated.

Example:

Investigating whether customer gender and product preference are independent.

### Important Concepts

\*_Null Hypothesis (H0)_

The two categorical variables are independent.

\*_Alternative Hypothesis (H1)_

The two categorical variables are associated.

### P-Value

The p-value helps determine whether the observed result provides sufficient evidence against the null hypothesis.

A common significance level is:

```text
α = 0.05
```

If:

```text
p-value < 0.05
```

We reject the null hypothesis at the 5% significance level.

If:

```text
p-value >= 0.05
```

We do not have sufficient evidence to reject the null hypothesis.

The result should be interpreted in the context of the data and the test assumptions.

## 4.12 EDA Analytical Workflow

1. Understand the dataset.
2. Identify numerical and categorical variables.
3. Calculate descriptive statistics.
4. Examine frequency distributions.
5. Identify possible outliers.
6. Visualise individual variables.
7. Compare relationships between variables.
8. Calculate correlations where appropriate.
9. Apply statistical tests when appropriate.
10. Summarise analytical findings.

## 4.13 Important Functions Reference

| Function | Purpose |
| -------- | ------- |

| `describe()` | Descriptive statistics |
| `value_counts()` | Frequency distribution |
| `groupby()` | Group-based analysis |
| `pivot_table()` | Summarise data across categories |
| `corr()` | Correlation matrix |
| `sns.histplot()` | Histogram |
| `sns.boxplot()` | Boxplot |
| `sns.scatterplot()` | Scatter plot |
| `sns.regplot()` | Regression plot |
| `sns.heatmap()` | Heatmap |
| `plt.show()` | Display visualisation |

## 4.14 Key Takeaways

- EDA helps understand data before modelling.
- Univariate analysis examines one variable.
- Bivariate analysis examines two variables.
- Multivariate analysis examines several variables.
- Descriptive statistics summarise data.
- Frequency distributions show how often values occur.
- Grouping and pivot tables help compare categories.
- Boxplots help identify potential outliers.
- Scatter plots help identify relationships.
- Pearson correlation measures linear association.
- Chi-Square tests examine relationships between categorical variables.
- Correlation does not establish causation.

## 4.15 Assessment Preparation

1. What is Exploratory Data Analysis?
2. Why is EDA important?
3. What is the difference between univariate and bivariate analysis?
4. What is multivariate analysis?
5. What is descriptive statistics?
6. What is frequency distribution?
7. What does `value_counts()` do?
8. What is the purpose of `groupby()`?
9. What is a pivot table?
10. What is a histogram?
11. What information does a boxplot provide?
12. What is an outlier?
13. What is a scatter plot?
14. What is a heatmap?
15. What is correlation?
16. What is Pearson correlation?
17. What is the difference between positive and negative correlation?
18. Does correlation prove causation?
19. What is the Chi-Square test?
20. What is the null hypothesis?
21. What does a p-value represent?

---

## 5. Module 04 – Model Development

## 5.1 Module Overview

Model Development introduces statistical modelling techniques used to understand relationships between variables and make predictions.

The course focuses on regression analysis.

Regression is a statistical and machine learning technique used to estimate the relationship between a dependent variable and one or more independent variables.

The module introduces:

- Simple Linear Regression
- Multiple Linear Regression
- Polynomial Regression
- Model fitting
- Prediction
- Regression evaluation
- Feature scaling
- Machine learning pipelines

## 5.2 What is a Regression Model?

A regression model describes the relationship between variables.

It can be used to predict a numerical outcome.

Examples:

- Predicting house prices.
- Predicting automobile prices.
- Estimating sales revenue.
- Forecasting demand.

### Dependent Variable

The dependent variable is the outcome that the model attempts to predict.

It is commonly represented by:

```text
Y
```

### Independent Variable

An independent variable is an input feature used to predict the dependent variable.

It is commonly represented by:

```text
X
```

## 5.3 Simple Linear Regression (SLR)

Simple Linear Regression uses one independent variable to predict one dependent variable.

General equation:

```text
Y = b0 + b1X
```

Where:

- Y = Predicted dependent variable
- X = Independent variable
- b0 = Intercept
- b1 = Regression coefficient or slope

### Intercept

The intercept represents the predicted value of Y when X equals zero.

### Slope

The slope represents the expected change in Y for a one-unit increase in X.

### Example

Predicting automobile price using highway fuel efficiency.

Only one independent variable is used.

## 5.4 Multiple Linear Regression (MLR)

Multiple Linear Regression uses two or more independent variables to predict a dependent variable.

General equation:

```text
Y = b0 + b1X1 + b2X2 + ... + bnXn
```

Where:

- Y = Predicted outcome
- X1, X2, ... Xn = Independent variables
- b0 = Intercept
- b1, b2, ... bn = Regression coefficients

### \_Example

Predicting automobile price using:

- Engine size
- Horsepower
- Vehicle weight
- Highway mileage
- Fuel type

### SLR vs MLR

| Feature | SLR | MLR |
| ------- | --- | --- |

| Independent variables | One | Two or more |
| Model complexity | Lower | Higher |
| Equation | Y = b0 + b1X | Y = b0 + b1X1 + ... |
| Application | One-feature prediction | Multiple-feature prediction |

## 5.5 Polynomial Regression

Polynomial Regression is used to model relationships that are not adequately represented by a straight line.

It introduces higher-degree powers of the independent variable.

General second-degree equation:

```text
Y = b0 + b1X + b2X²
```

Third-degree equation:

```text
Y = b0 + b1X + b2X² + b3X³
```

Polynomial Regression can capture curved relationships.

### Why Use Polynomial Regression?

- Some relationships are non-linear.
- A straight-line model may not represent the data adequately.
- Higher-degree features can help capture curvature.

### Important Consideration

Increasing polynomial degree increases model complexity.

A very complex polynomial model may fit training data well but perform poorly on new data.

## 5.6 Model Fitting

Model fitting means training a model using available observations.

The model estimates its coefficients from the training data.

In Scikit-learn:

```python
model.fit(X, Y)
```

Where:

- X contains independent variables.
- Y contains the target variable.

## 5.7 Prediction

After training a model, we can use it to estimate new values.

Scikit-learn provides:

```python
model.predict(X_new)
```

The model uses the learned relationship to generate predictions.

### Prediction Validation

Predictions must make sense in the real-world context.

For example:

- A predicted vehicle price should be economically reasonable.
- Predictions should not be negative when negative values are impossible.
- Input values should fall within a meaningful range.

A model can produce mathematically valid predictions that are not practically meaningful.

## 5.8 Regression Coefficients

Regression coefficients describe the contribution associated with each independent variable in a fitted model.

For Simple Linear Regression:

- The intercept represents the baseline predicted value.
- The slope represents the expected change in the target for one unit of change in the feature.

In Scikit-learn, coefficients can be inspected using:

```python
model.coef_
```

The intercept can be inspected using:

```python
model.intercept_
```

Coefficient interpretation depends on the model, variable units and other features included.

## 5.9 Feature Scaling

Different independent variables may have different numerical ranges.

Example:

- Age: 20–70
- Income: 10,000–500,000
- Engine Size: 100–500

Feature scaling transforms variables into comparable numerical scales.

It is particularly useful for algorithms that are sensitive to feature magnitude.

### StandardScaler

StandardScaler standardises features using their mean and standard deviation.

The transformation is:

```text
Z = (X - Mean) / Standard Deviation
```

In Scikit-learn:

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)
```

## 5.10 Scikit-learn Pipeline

A Pipeline combines multiple machine learning operations into a single workflow.

Instead of executing every transformation separately, we can organise them sequentially.

Example pipeline:

```text
Input Data
    |
StandardScaler
    |
PolynomialFeatures
    |
LinearRegression
    |
Predicted Output
```

### Why Use a Pipeline?

- Organises multiple modelling steps.
- Reduces repetitive code.
- Provides a consistent transformation sequence.
- Makes model development easier to manage.

### Example_1

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.linear_model import LinearRegression

Input = [
    ("scale", StandardScaler()),
    ("polynomial", PolynomialFeatures(include_bias=False)),
    ("model", LinearRegression())
]

pipe = Pipeline(Input)
```

## 5.11 Model Evaluation Concepts Introduced in Model Development

Model development includes initial evaluation to understand whether the model represents the data adequately.

The course discusses:

- Regression plots
- Residual plots
- Distribution plots
- Mean Squared Error
- R-squared

### Regression_Plot

A regression plot displays observations and a fitted regression line.

It helps identify:

- Positive trends
- Negative trends
- Non-linear behaviour
- General fit of a linear relationship

### Residual Plot

A residual is the difference between the actual value and predicted value.

Formula:

```text
Residual = Actual Value - Predicted Value
```

A residual plot displays residuals against the independent variable or fitted values.

Interpretation:

- Randomly scattered residuals around zero may support a suitable linear model.
- A curved pattern may indicate non-linearity.
- A funnel-shaped pattern may indicate changing error variance.
- Systematic patterns may indicate that the model does not capture important data structure.

### Distribution Plot

A distribution plot helps compare the distribution of actual values and predicted values.

It can reveal differences between the model's predictions and observed outcomes.

## 5.12 Mean Squared Error (MSE)

Mean Squared Error measures the average squared difference between actual and predicted values.

Formula:

```text
MSE = (1/n) × Σ(Actual - Predicted)²
```

Where:

- n = Number of observations
- Actual = Observed values
- Predicted = Model predictions

### Interpretation

- Lower MSE generally indicates smaller prediction errors.
- Higher MSE indicates larger squared prediction errors.
- MSE is expressed in squared units of the target variable.

MSE is sensitive to large errors because the differences are squared.

## 5.13 R-Squared

R-squared measures the proportion of variation in the dependent variable explained by the model.

It is also known as the coefficient of determination.

A higher R-squared generally indicates that the model explains more variation in the target variable.

### Interpretation\_

| R-squared | General Interpretation |
| --------- | ---------------------- |

| 1.0 | Perfect fit on the evaluated data |
| Close to 1 | High explained variation |
| Close to 0 | Low explained variation |
| Negative | Model performs worse than predicting the mean on the evaluated data |

An acceptable R-squared value depends on the application and data.

A high R-squared does not automatically mean the model is suitable for prediction.

## 5.14 Comparing SLR and MLR

A Multiple Linear Regression model may achieve a lower training error than a Simple Linear Regression model because it uses additional features.

However, adding more variables does not automatically produce a better model.

The model must also be evaluated using appropriate testing methods.

The same caution applies to Polynomial Regression.

A more complex model can achieve better training performance while having poor generalisation.

## 5.15 Prediction and Decision-Making

The course emphasises that model evaluation should not depend on one numerical score alone.

A reliable assessment should consider:

1. Visualisation.
2. Numerical evaluation measures.
3. Comparison between different models.
4. Whether predictions make practical sense.
5. Whether the input values are realistic.

The analyst should examine model coefficients and predicted values to understand model behaviour.

## 5.16 Important Functions and Attributes

| Function / Attribute | Purpose |
| -------------------- | ------- |

| `LinearRegression()` | Create linear regression model |
| `fit()` | Train the model |
| `predict()` | Generate predictions |
| `score()` | Calculate model R-squared for regression |
| `coef_` | Access regression coefficients |
| `intercept_` | Access model intercept |
| `StandardScaler()` | Standardise features |
| `PolynomialFeatures()` | Generate polynomial features |
| `Pipeline()` | Combine modelling steps |

## 5.17 Key Takeaways

- Regression predicts numerical outcomes.
- SLR uses one independent variable.
- MLR uses multiple independent variables.
- Polynomial Regression models curved relationships.
- `fit()` trains a model.
- `predict()` generates predictions.
- Regression coefficients help explain model behaviour.
- StandardScaler standardises numerical features.
- Pipelines combine multiple modelling operations.
- Residual plots help identify model problems.
- MSE measures average squared prediction error.
- R-squared measures explained variation.
- Predictions must be checked for practical reasonableness.
- A higher training score does not guarantee better real-world performance.

## 5.18 Assessment Preparation

1. What is a regression model?
2. What is the dependent variable?
3. What is an independent variable?
4. What is Simple Linear Regression?
5. What is Multiple Linear Regression?
6. What is the difference between SLR and MLR?
7. What is the purpose of the regression coefficient?
8. What is an intercept?
9. What is Polynomial Regression?
10. Why is feature scaling important?
11. What is StandardScaler?
12. What is a Scikit-learn Pipeline?
13. What does `fit()` do?
14. What does `predict()` do?
15. What is a residual?
16. What does a residual plot indicate?
17. What is Mean Squared Error?
18. What is R-squared?
19. Does a higher R-squared always indicate a better predictive model?
20. Why should predictions be checked for practical reasonableness?

---

## 6. Module 05 – Model Evaluation and Refinement

## Source Availability Status

The original Module 05 theory transcripts and lesson summaries were not available in the retrieved Course 07 Theory Chat materials.

The practical learning materials separately identify topics including:

- Training and testing datasets.
- Train-test splitting.
- Ridge Regression.
- Regularisation parameter (alpha).
- Polynomial Ridge Regression.
- Test-set R-squared.

These are practical topics, not a verified replacement for the original Module 05 theory lessons.

**Theory transcript consolidation: Pending source material.**

Do not treat this section as a completed theory summary.

---

## 7. Module 06 – Final Assignment

## Source Availability_Status

The original Module 06 theory transcripts and lesson summaries were not available in the retrieved Course 07 Theory Chat materials.

The practical project reference identifies the House Sales in King County dataset and the regression analysis assignment.

However, the original Module 06 theory lessons have not been verified.

**Theory transcript consolidation: Pending source material.**

Do not treat the practical assignment instructions as a substitute for the original theory content.

---

## 8. Essential Python Functions Reference

## Pandas

| Function | Purpose |
| -------- | ------- |

| `read_csv()` | Import CSV |
| `head()` | Display first rows |
| `tail()` | Display last rows |
| `dtypes` | Inspect column data types |
| `info()` | Inspect DataFrame structure |
| `describe()` | Generate descriptive statistics |
| `isnull()` | Identify missing values |
| `dropna()` | Remove missing records |
| `fillna()` | Fill missing values |
| `astype()` | Convert data types |
| `value_counts()` | Count unique values |
| `groupby()` | Group observations |
| `pivot_table()` | Summarise data |
| `corr()` | Calculate correlation |

## NumPy

| Function | Purpose |
| -------- | ------- |

| `mean()` | Calculate average |
| `std()` | Calculate standard deviation |
| `array()` | Create NumPy array |
| `arange()` | Generate numerical sequences |

## Matplotlib

| Function | Purpose |
| -------- | ------- |

| `plot()` | Create line plot |
| `scatter()` | Create scatter plot |
| `hist()` | Create histogram |
| `show()` | Display chart |

## Seaborn

| Function | Purpose |
| -------- | ------- |

| `histplot()` | Histogram |
| `boxplot()` | Boxplot |
| `scatterplot()` | Scatter plot |
| `regplot()` | Regression plot |
| `heatmap()` | Heatmap |

## Scikit-learn

| Function / Class | Purpose |
| ---------------- | ------- |

| `LinearRegression()` | Linear Regression |
| `StandardScaler()` | Feature standardisation |
| `PolynomialFeatures()` | Polynomial transformation |
| `Pipeline()` | Combine modelling steps |
| `fit()` | Train model |
| `predict()` | Generate predictions |
| `score()` | Calculate model score |

---

## 9. Important Statistical Concepts

| Concept | Definition |
| ------- | ---------- |

| Mean | Arithmetic average |
| Median | Middle value |
| Mode | Most frequent value |
| Variance | Measure of squared dispersion |
| Standard Deviation | Measure of spread |
| Quartile | Division of ordered data into four sections |
| IQR | Difference between third and first quartiles |
| Correlation | Measure of association |
| Pearson Correlation | Measure of linear correlation |
| P-value | Probability of observing results at least as extreme under the null hypothesis |
| Null Hypothesis | Default statistical assumption |
| Regression | Statistical modelling of relationships |
| Residual | Difference between actual and predicted values |
| MSE | Average squared prediction error |
| R-squared | Proportion of variation explained by a regression model |

---

## 10. Important Machine Learning Concepts

| Concept | Explanation |
| ------- | ----------- |

| Feature | Input variable |
| Target | Variable to predict |
| Training | Learning model parameters from data |
| Prediction | Estimating unknown values |
| Regression | Predicting numerical outcomes |
| Linear Regression | Modelling linear relationships |
| Multiple Regression | Using multiple input variables |
| Polynomial Regression | Modelling polynomial relationships |
| Feature Scaling | Transforming feature scales |
| Standardisation | Scaling based on mean and standard deviation |
| Pipeline | Sequential combination of processing and modelling steps |
| Model Evaluation | Measuring model performance |
| Overfitting | Model learns training-specific patterns that do not generalise well |
| Underfitting | Model is too simple to capture important patterns |
| Generalisation | Model performance on unseen data |

---

## 11. Course 07 – Important Revision Questions

## Module 01 – Importing Data Sets

1. What is a dataset?
2. What is a DataFrame?
3. What is Pandas?
4. What is a CSV file?
5. How do you import CSV data?
6. What is the purpose of `header=None`?
7. What is the difference between `head()` and `tail()`?
8. What does `describe()` provide?
9. What is DB-API?
10. What are connection and cursor objects?

## Module 02 – Data Wrangling

1. What is Data Wrangling?
2. What is data preprocessing?
3. How do you identify missing values?
4. What is mean imputation?
5. What is data formatting?
6. Why is data type conversion important?
7. What is normalisation?
8. What is standardisation?
9. What is binning?
10. What is One-Hot Encoding?

## Module 03 – Exploratory Data Analysis

1. What is EDA?
2. What is univariate analysis?
3. What is bivariate analysis?
4. What is multivariate analysis?
5. What are descriptive statistics?
6. What is a frequency distribution?
7. What is a boxplot?
8. What is a scatter plot?
9. What is a correlation matrix?
10. What is Pearson correlation?
11. What is the Chi-Square test?
12. What is the difference between correlation and causation?

## Module 04 – Model Development

1. What is regression?
2. What is Simple Linear Regression?
3. What is Multiple Linear Regression?
4. What is Polynomial Regression?
5. What is a dependent variable?
6. What is an independent variable?
7. What is a regression coefficient?
8. What is feature scaling?
9. What is StandardScaler?
10. What is a Pipeline?
11. What is a residual?
12. What is MSE?
13. What is R-squared?
14. What is the purpose of prediction?
15. Why should predictions be validated?

---

## 12. Final Learning Outcomes

The available theory materials establish the following learning outcomes.

After completing the documented theory sections, learners should understand:

- Data importing and DataFrame fundamentals.
- Initial dataset inspection.
- Descriptive statistics.
- Python database connectivity concepts.
- Data preprocessing and cleaning.
- Missing-value treatment.
- Data formatting and transformation.
- Normalisation and standardisation.
- Binning and One-Hot Encoding.
- Exploratory Data Analysis.
- Frequency distributions.
- Data grouping and pivot tables.
- Data visualisation techniques.
- Correlation and statistical testing.
- Simple and Multiple Linear Regression.
- Polynomial Regression.
- Feature scaling and pipelines.
- Residual analysis.
- MSE and R-squared.
- Prediction and model interpretation.

---

## 13. Study Strategy – Explain → Show → Do → Fix → Master

Use the following learning sequence for each topic.

## Explain

Understand the concept, terminology and purpose.

## Show

Review the instructor's examples and Python syntax.

## Do

Implement the concept in a Jupyter Notebook.

## Fix

Identify errors, understand why they occur and correct them.

## Master

Explain the concept independently and apply it to a new dataset.

---

## 14. Documentation Status

**Course:** IBM Data Analyst Professional Certificate

**Course Number:** 07

**Course Title:** Data Analysis with Python

**Document:** Consolidated Theory Study Notes

**Available Theory Coverage:** Modules 01–04

**Pending Source Verification:** Modules 05–06

**Companion Document:** C07 Practical Study Notes

**Primary Purpose:** Learning, revision, practical preparation and assessment preparation.

**Documentation Principle:** Theory explanations are consolidated from the available Course 07 theory discussions. Missing original lesson material is explicitly identified rather than replaced with unverified course content.

**End of Course 07 Theory Study Notes**# IBM Data Analyst Professional Certificate

## Course 07 – Data Analysis with_Python

## Consolidated Theory Study_Notes

---

## 1. Course_Overview

Data Analysis with Python introduces the use of Python programming and its libraries to analyse, understand, visualise and interpret data.

The course explains how raw data is imported, cleaned, explored and transformed into meaningful information. It also introduces statistical analysis and machine learning techniques, particularly regression models.

Python provides a flexible environment for data analysis because it combines programming capabilities with powerful libraries such as Pandas, NumPy, Matplotlib, Seaborn and Scikit-learn.

## Learning_Objectives

After studying the available course theory, learners should understand:

- How to import datasets into Python.
- How to inspect and understand data structures.
- How to identify and handle missing data.
- How to clean and transform datasets.
- How to perform Exploratory Data Analysis.
- How to use descriptive statistics.
- How to visualise relationships between variables.
- How to understand correlation.
- How to develop regression models.
- How to evaluate model performance.
- How to use Python database connectivity concepts.

## Course_Modules

| Module | Topic |
| ------ | ----- |

| 01 | Importing Data Sets |
| 02 | Data Wrangling |
| 03 | Exploratory Data Analysis |
| 04 | Model Development |
| 05 | Model Evaluation and Refinement |
| 06 | Final Assignment |

## Tools and_Technologies

| Tool / Library | Purpose |
| -------------- | ------- |

| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Scikit-learn | Machine learning |
| Jupyter Notebook | Interactive Python environment |
| SQL | Database querying |
| DB-API | Python database connectivity |

---

## 2. Module 01_Importing Data Sets

## 2.1 Module_Overview

Data analysis begins with importing data from different sources.

Before analysing data, we must understand where the data comes from, how it is structured and how Python can access it.

Python supports different data sources, including:

- CSV files
- Excel files
- Databases
- Web-based data sources
- Other structured file formats

The course introduces the process of importing datasets into Python using Pandas.

The Automobile dataset is used in the theory examples to explain data importing and initial data inspection.

## 2.2 What is a Dataset ?

A dataset is a collection of related information organised into rows and columns.

Example:

| Make | Fuel Type | Engine Size | Price |
| ---- | --------- | ----------: | ----: |

| Toyota | Gas | 130 | 15000 |
| Honda | Gas | 150 | 18000 |
| BMW | Gas | 200 | 35000 |

Each row represents an observation.

Each column represents a variable or feature.

## 2.3 Important Terminology

**Observation**

An individual record in a dataset. Usually represented by a row.

**Variable**

A characteristic or attribute being measured. Usually represented by a column.

**Data Type**

Describes the kind of information stored in a variable.

Examples:

- Integer
- Float
- String
- Boolean
- Date

**DataFrame**

A two-dimensional Pandas structure containing rows and columns.

**Header**

The row containing column names.

**Index**

The identifier used to locate rows in a DataFrame.

## 2.4 Importing Python Libraries

Python libraries contain reusable functions and tools.

Pandas is the primary library introduced for handling structured datasets.

```python
import pandas as pd
import numpy as np
```

Explanation:

- `pandas` is imported using the alias `pd`.
- `numpy` is imported using the alias `np`.

These aliases are commonly used throughout Python data analysis.

## 2.5 Importing a CSV Dataset

CSV stands for Comma-Separated Values.

It is a widely used format for storing tabular data.

```python
df = pd.read_csv("automobile.csv")
```

Explanation:

- `read_csv()` reads a CSV file.
- The imported information is stored in a Pandas DataFrame.
- `df` is the variable representing the DataFrame.

### Understanding the Header Parameter

Some CSV files contain column names in the first row.

Other files do not contain headers.

When a file does not contain column names, we can use:

```python
df = pd.read_csv("automobile.csv", header=None)
```

`header=None` tells Pandas not to treat the first row as column names.

## 2.6 Understanding Data Inspection

After importing a dataset, the next step is to inspect its structure.

Important operations:

### Display the First Rows

```python
df.head()
```

Displays the first five rows by default.

### Display the Last Rows

```python
df.tail()
```

Displays the last five rows by default.

### Display Column Data Types

```python
df.dtypes
```

Displays the data type of each column.

### Generate Descriptive Statistics

```python
df.describe()
```

Provides descriptive statistics for numerical columns.

### Display Dataset Information

```python
df.info()
```

Provides structural information such as:

- Number of entries
- Column names
- Non-null counts
- Data types
- Memory usage

**Important distinction:**

- `head()` displays the first rows.
- `tail()` displays the last rows.
- `info()` displays structural information.
- `dtypes` displays column data types.

## 2.7 Understanding Descriptive Statistics

Descriptive statistics summarise the characteristics of numerical data.

Important statistical terms:

| Statistic          | Explanation                      |
| ------------------ | -------------------------------- |
| Count              | Number of available observations |
| Mean               | Arithmetic average               |
| Standard Deviation | Measure of data spread           |
| Minimum            | Smallest value                   |
| 25%                | First quartile                   |
| 50%                | Median                           |
| 75%                | Third quartile                   |
| Maximum            | Largest value                    |

### Mean

The mean represents the average of a dataset.

Formula:

Mean = Sum of all observations / Number of observations

### Median

The median is the middle value when observations are arranged in ascending or descending order.

### Standard Deviation

Standard deviation measures how far observations typically spread around the mean.

A higher standard deviation indicates greater variability.

## 2.8 Accessing Databases Using Python

The course also introduces database connectivity.

Databases are important because large datasets are frequently stored in relational database management systems.

Python can communicate with databases through APIs.

### What is an API?

API stands for Application Programming Interface.

An API is a collection of functions that allows one software application to communicate with another system or service.

### SQL API

A SQL API provides functions that allow an application to communicate with a Database Management System (DBMS).

The application sends SQL statements through API calls and receives query results and status information.

### Python DB-API

DB-API is a standard Python interface for accessing relational databases.

It allows developers to use a consistent programming approach across different database systems.

### Main DB-API Concepts

**1. Connection Object**

Establishes a connection between Python and the database.

It is also used to manage database transactions.

**2. Cursor Object**

Used to execute SQL statements and retrieve query results.

**3. Commit**

Saves pending database transactions.

**4. Rollback**

Reverses pending transactions.

**5. Close**

Closes the database connection and releases resources.

### Database Access Workflow

1. Import the database module.
2. Establish a database connection.
3. Create a cursor object.
4. Execute SQL queries.
5. Retrieve query results.
6. Commit or roll back transactions when required.
7. Close the database connection.

### Conceptual Python Example

```python
# Import the database module
import sqlite3

# Establish database connection
connection = sqlite3.connect("company.db")

# Create cursor
cursor = connection.cursor()

# Execute SQL query
cursor.execute("SELECT * FROM employees")

# Retrieve results
results = cursor.fetchall()

# Display results
print(results)

# Close connection
connection.close()
```

This is an illustrative SQLite example of the DB-API workflow.

## 2.9 Important Functions Reference

| Function        | Purpose                         |
| --------------- | ------------------------------- |
| `pd.read_csv()` | Import CSV data                 |
| `head()`        | Display first rows              |
| `tail()`        | Display last rows               |
| `dtypes`        | Inspect column types            |
| `describe()`    | Generate descriptive statistics |
| `info()`        | Inspect DataFrame structure     |
| `connect()`     | Establish database connection   |
| `cursor()`      | Create database cursor          |
| `execute()`     | Execute SQL statement           |
| `fetchall()`    | Retrieve all query results      |
| `commit()`      | Save transaction                |
| `rollback()`    | Reverse transaction             |
| `close()`       | Release connection resources    |

## 2.10 Key Takeaways

- Data importing is the first stage of data analysis.
- Pandas is used to import and manage structured data.
- A DataFrame represents tabular data.
- `read_csv()` imports CSV files.
- `head()` and `tail()` help inspect records.
- `dtypes` identifies column data types.
- `describe()` summarises numerical information.
- DB-API provides a standard approach for Python database connectivity.
- Database connections should be closed after use.

## 2.11 Assessment Preparation

1. What is a DataFrame?
2. What is the difference between an observation and a variable?
3. What is the purpose of Pandas?
4. What does `read_csv()` do?
5. What is the purpose of `header=None`?
6. What is the difference between `head()` and `tail()`?
7. What information does `describe()` provide?
8. What is the difference between `info()` and `dtypes`?
9. What is an API?
10. What is DB-API?
11. What is the purpose of a connection object?
12. What is the purpose of a cursor object?
13. What is the difference between commit and rollback?
14. Why should database connections be closed?

---

# 3. Module 02 – Data Wrangling

## 3.1 Module Overview

Data Wrangling is the process of converting raw data into a clean and usable format.

Real-world data is rarely ready for analysis.

It may contain:

- Missing values
- Incorrect data types
- Inconsistent formats
- Duplicate records
- Unnecessary columns
- Different measurement units
- Categorical information requiring transformation

Data Wrangling prepares the dataset for Exploratory Data Analysis and modelling.

## 3.2 What is Data Preprocessing?

Data preprocessing is the process of preparing raw data before analysis or machine learning.

It includes:

1. Data cleaning
2. Data formatting
3. Data normalisation
4. Data transformation
5. Feature encoding

Good preprocessing improves data quality and helps analytical models work correctly.

## 3.3 Missing Values

Missing values occur when information is unavailable for a particular observation.

Common representations include:

- NaN
- None
- Blank cells
- Null values

Missing data can affect statistical calculations and machine learning models.

### Methods of Handling Missing Values

**1. Check Missing Values**

```python
df.isnull()
```

Identifies missing values.

**2. Count Missing Values**

```python
df.isnull().sum()
```

Counts missing values in each column.

**3. Remove Missing Records**

```python
df.dropna()
```

Removes rows containing missing values by default.

**4. Replace Missing Values**

```python
df.fillna(0)
```

Replaces missing values with zero.

**5. Mean Imputation**

Replace missing numerical values with the mean of the available observations.

Mean imputation is suitable only when the mean is an appropriate replacement for the variable and the missing-data pattern supports that choice.

## 3.4 Data Formatting

Data formatting means converting data into a consistent and appropriate format.

Examples:

- Converting strings into numerical values.
- Converting numerical values into the correct data type.
- Standardising date formats.
- Converting measurement units.
- Correcting inconsistent entries.

### Data Type Conversion

The `astype()` function changes a column's data type.

```python
df["column_name"] = df["column_name"].astype(int)
```

This converts the selected column into integer format, provided the values are compatible.

### Unit Conversion

Different datasets may use different measurement units.

For example:

- Miles and kilometres
- Pounds and kilograms
- Fahrenheit and Celsius

Before comparing measurements, they must be converted into a consistent unit.

Example:

```text
Kilometres = Miles × 1.60934
```

## 3.5 Data Normalisation

Normalisation is a technique used to transform numerical variables into a common scale.

Different variables may have very different ranges.

For example:

- Age: 18–70
- Income: 10,000–500,000
- Engine Size: 100–500

Variables with large numerical ranges can dominate certain analytical calculations.

Normalisation helps bring variables into comparable scales.

### Min-Max Normalisation

Min-Max normalisation transforms values into a specified range, commonly 0 to 1.

Formula:

```text
X_normalized = (X - X_min) / (X_max - X_min)
```

### Z-Score Standardisation

Standardisation transforms values based on the mean and standard deviation.

Formula:

```text
Z = (X - Mean) / Standard Deviation
```

A standardised variable generally has:

- Mean approximately equal to 0.
- Standard deviation approximately equal to 1.

**Important distinction:**

Normalisation and standardisation are different scaling techniques.

## 3.6 Data Binning

Binning converts continuous numerical values into discrete categories or groups.

It simplifies numerical data and helps identify patterns.

Example:

Suppose customer ages are grouped into categories.

| Age | Category    |
| --: | ----------- |
|  18 | Young       |
|  32 | Adult       |
|  55 | Middle-aged |
|  70 | Senior      |

Instead of analysing every individual age, we analyse age groups.

### Why Use Binning?

- Simplifies continuous numerical data.
- Helps identify patterns.
- Makes frequency analysis easier.
- Supports categorical comparisons.

## 3.7 One-Hot Encoding

Machine learning algorithms generally require numerical inputs.

Categorical variables contain labels rather than numerical measurements.

Example:

```text
Fuel Type:
Gas
Diesel
Electric
```

One-Hot Encoding converts categories into separate binary columns.

Example:

| Fuel Type | Gas | Diesel | Electric |
| --------- | --: | -----: | -------: |
| Gas       |   1 |      0 |        0 |
| Diesel    |   0 |      1 |        0 |
| Electric  |   0 |      0 |        1 |

Each category is represented by a separate column.

### Why Use One-Hot Encoding?

- Converts categorical information into numerical format.
- Makes categorical features usable in many machine learning models.
- Avoids treating nominal categories as naturally ordered numerical values.

## 3.8 Important Functions Reference

| Function        | Purpose                            |
| --------------- | ---------------------------------- |
| `isnull()`      | Identify missing values            |
| `sum()`         | Count missing values               |
| `dropna()`      | Remove missing records             |
| `fillna()`      | Fill missing values                |
| `replace()`     | Replace specified values           |
| `mean()`        | Calculate average                  |
| `astype()`      | Change data type                   |
| `get_dummies()` | Create dummy variables             |
| `cut()`         | Divide continuous values into bins |

## 3.9 Data Wrangling Workflow

1. Inspect the dataset.
2. Identify missing values.
3. Examine incorrect data types.
4. Remove or replace missing values appropriately.
5. Convert measurement units if necessary.
6. Apply normalisation or standardisation when required.
7. Group continuous values through binning when appropriate.
8. Encode categorical variables.
9. Validate the transformed dataset.

## 3.10 Key Takeaways

- Data Wrangling prepares raw data for analysis.
- Missing values must be identified and handled appropriately.
- Data formatting ensures consistency.
- `astype()` changes data types.
- Normalisation transforms numerical scales.
- Binning converts continuous data into categories.
- One-Hot Encoding converts categorical variables into binary columns.
- Data preprocessing is an important foundation for machine learning.

## 3.11 Assessment Preparation

1. What is Data Wrangling?
2. What is data preprocessing?
3. What are missing values?
4. What is mean imputation?
5. What is the purpose of `fillna()`?
6. What is the difference between `dropna()` and `fillna()`?
7. What is data formatting?
8. What does `astype()` do?
9. What is normalisation?
10. What is the difference between normalisation and standardisation?
11. What is data binning?
12. What is One-Hot Encoding?
13. Why is categorical encoding necessary?
14. Why is data preprocessing important before machine learning?

---

# 4. Module 03 – Exploratory Data Analysis (EDA)

## 4.1 Module Overview

Exploratory Data Analysis is the process of examining and understanding data before developing statistical or machine learning models.

EDA helps analysts discover:

- Data distributions
- Patterns
- Trends
- Relationships
- Outliers
- Correlations
- Potential data-quality problems

The objective is to understand the dataset and identify meaningful information.

EDA combines descriptive statistics, data visualisation and analytical techniques.

## 4.2 Why is EDA Important?

EDA helps answer questions such as:

- What does the dataset contain?
- Which variables are important?
- Are there missing values?
- Are there unusual observations?
- How are variables distributed?
- Are two variables related?
- Are there patterns that require further investigation?

EDA helps determine which analytical methods may be suitable for the data.

## 4.3 Types of Data Analysis

### Univariate Analysis

Analysis of a single variable.

Example:

Studying the distribution of vehicle prices.

### Bivariate Analysis

Analysis of the relationship between two variables.

Example:

Studying the relationship between engine size and vehicle price.

### Multivariate Analysis

Analysis involving three or more variables.

Example:

Studying how engine size, horsepower, fuel type and vehicle weight jointly relate to price.

## 4.4 Descriptive Statistics

Descriptive statistics summarise the main characteristics of a dataset.

Important measures include:

**Mean:** Average value.

**Median:** Middle value.

**Mode:** Most frequently occurring value.

**Variance:** Average squared deviation from the mean, using the appropriate variance definition.

**Standard Deviation:** Square root of variance.

**Minimum:** Lowest value.

**Maximum:** Highest value.

**Quartiles:** Values dividing ordered observations into four sections.

**Interquartile Range (IQR):**

```text
IQR = Q3 - Q1
```

IQR measures the spread of the middle 50% of observations.

## 4.5 Frequency Distribution

Frequency distribution shows how often each value or category occurs.

Example:

| Vehicle Type | Frequency |
| ------------ | --------: |
| Sedan        |        25 |
| SUV          |        18 |
| Hatchback    |        12 |

Frequency analysis helps understand the distribution of categorical or discrete variables.

### Pandas Function

```python
df["column_name"].value_counts()
```

This counts the occurrences of each unique value.

## 4.6 Grouping Data

Grouping allows analysts to summarise observations according to categories.

Example:

Calculating average vehicle prices for each vehicle type.

```python
df.groupby("vehicle_type")["price"].mean()
```

Grouping helps identify differences between categories.

## 4.7 Pivot Tables

Pivot tables summarise data using multiple categorical dimensions.

They allow analysts to compare numerical measurements across categories.

Example:

```python
pd.pivot_table(
    df,
    values="price",
    index="fuel_type",
    columns="body_style",
    aggfunc="mean"
)
```

This calculates average prices for combinations of fuel type and body style.

## 4.8 Data Visualisation

Data visualisation presents information using graphical representations.

It helps analysts understand patterns that may be difficult to identify from tables alone.

Important visualisation techniques:

### Histogram

Displays the distribution of a numerical variable.

Useful for identifying:

- Distribution shape
- Concentration
- Skewness
- Spread

### Boxplot

Displays:

- Median
- First quartile
- Third quartile
- Interquartile range
- Potential outliers

### Scatter Plot

Displays the relationship between two numerical variables.

Each point represents an observation.

Useful for identifying:

- Positive relationships
- Negative relationships
- Clusters
- Non-linear patterns
- Outliers

### Regression Plot

Displays a scatter plot with a fitted regression line.

Useful for examining the direction of a relationship and its approximate linear trend.

### Heatmap

Uses colours to represent numerical values in a matrix.

A correlation heatmap helps identify relationships between multiple numerical variables.

## 4.9 Correlation Analysis

Correlation measures the strength and direction of association between two variables.

The Pearson correlation coefficient is commonly used to measure linear correlation.

Its value ranges from -1 to +1.

| Correlation | Interpretation                      |
| ----------- | ----------------------------------- |
| +1          | Perfect positive linear correlation |
| Close to +1 | Strong positive linear relationship |
| 0           | No linear correlation               |
| Close to -1 | Strong negative linear relationship |
| -1          | Perfect negative linear correlation |

### Positive Correlation

When one variable increases, the other variable tends to increase.

Example:

An increase in engine size may be associated with an increase in vehicle price.

### Negative Correlation

When one variable increases, the other variable tends to decrease.

Example:

An increase in fuel efficiency may be associated with a decrease in fuel consumption.

### No Linear Correlation

There is no meaningful linear relationship between the variables.

However, a non-linear relationship may still exist.

### Important Principle

Correlation does not prove causation.

Two variables may be correlated without one directly causing the other.

## 4.10 Pearson Correlation

Pearson correlation measures the strength and direction of a linear relationship between two numerical variables.

The coefficient is commonly represented by:

```text
r
```

A Pearson correlation coefficient closer to:

- +1 indicates a stronger positive linear relationship.
- -1 indicates a stronger negative linear relationship.
- 0 indicates a weaker linear relationship.

The Pearson correlation coefficient can be calculated using Pandas:

```python
df.corr()
```

The resulting matrix shows pairwise correlations among numerical columns.

## 4.11 Chi-Square Test

The Chi-Square test is a statistical method used to examine relationships between categorical variables.

A common application is the Chi-Square Test of Independence.

It helps determine whether two categorical variables are statistically associated.

Example:

Investigating whether customer gender and product preference are independent.

### Important Concepts

**Null Hypothesis (H0)**

The two categorical variables are independent.

**Alternative Hypothesis (H1)**

The two categorical variables are associated.

### P-Value

The p-value helps determine whether the observed result provides sufficient evidence against the null hypothesis.

A common significance level is:

```text
α = 0.05
```

If:

```text
p-value < 0.05
```

We reject the null hypothesis at the 5% significance level.

If:

```text
p-value >= 0.05
```

We do not have sufficient evidence to reject the null hypothesis.

The result should be interpreted in the context of the data and the test assumptions.

## 4.12 EDA Analytical Workflow

1. Understand the dataset.
2. Identify numerical and categorical variables.
3. Calculate descriptive statistics.
4. Examine frequency distributions.
5. Identify possible outliers.
6. Visualise individual variables.
7. Compare relationships between variables.
8. Calculate correlations where appropriate.
9. Apply statistical tests when appropriate.
10. Summarise analytical findings.

## 4.13 Important Functions Reference

| Function            | Purpose                          |
| ------------------- | -------------------------------- |
| `describe()`        | Descriptive statistics           |
| `value_counts()`    | Frequency distribution           |
| `groupby()`         | Group-based analysis             |
| `pivot_table()`     | Summarise data across categories |
| `corr()`            | Correlation matrix               |
| `sns.histplot()`    | Histogram                        |
| `sns.boxplot()`     | Boxplot                          |
| `sns.scatterplot()` | Scatter plot                     |
| `sns.regplot()`     | Regression plot                  |
| `sns.heatmap()`     | Heatmap                          |
| `plt.show()`        | Display visualisation            |

## 4.14 Key Takeaways

- EDA helps understand data before modelling.
- Univariate analysis examines one variable.
- Bivariate analysis examines two variables.
- Multivariate analysis examines several variables.
- Descriptive statistics summarise data.
- Frequency distributions show how often values occur.
- Grouping and pivot tables help compare categories.
- Boxplots help identify potential outliers.
- Scatter plots help identify relationships.
- Pearson correlation measures linear association.
- Chi-Square tests examine relationships between categorical variables.
- Correlation does not establish causation.

## 4.15 Assessment Preparation

1. What is Exploratory Data Analysis?
2. Why is EDA important?
3. What is the difference between univariate and bivariate analysis?
4. What is multivariate analysis?
5. What is descriptive statistics?
6. What is frequency distribution?
7. What does `value_counts()` do?
8. What is the purpose of `groupby()`?
9. What is a pivot table?
10. What is a histogram?
11. What information does a boxplot provide?
12. What is an outlier?
13. What is a scatter plot?
14. What is a heatmap?
15. What is correlation?
16. What is Pearson correlation?
17. What is the difference between positive and negative correlation?
18. Does correlation prove causation?
19. What is the Chi-Square test?
20. What is the null hypothesis?
21. What does a p-value represent?

---

# 5. Module 04 – Model Development

## 5.1 Module Overview

Model Development introduces statistical modelling techniques used to understand relationships between variables and make predictions.

The course focuses on regression analysis.

Regression is a statistical and machine learning technique used to estimate the relationship between a dependent variable and one or more independent variables.

The module introduces:

- Simple Linear Regression
- Multiple Linear Regression
- Polynomial Regression
- Model fitting
- Prediction
- Regression evaluation
- Feature scaling
- Machine learning pipelines

## 5.2 What is a Regression Model?

A regression model describes the relationship between variables.

It can be used to predict a numerical outcome.

Examples:

- Predicting house prices.
- Predicting automobile prices.
- Estimating sales revenue.
- Forecasting demand.

### Dependent Variable

The dependent variable is the outcome that the model attempts to predict.

It is commonly represented by:

```text
Y
```

### Independent Variable

An independent variable is an input feature used to predict the dependent variable.

It is commonly represented by:

```text
X
```

## 5.3 Simple Linear Regression (SLR)

Simple Linear Regression uses one independent variable to predict one dependent variable.

General equation:

```text
Y = b0 + b1X
```

Where:

- Y = Predicted dependent variable
- X = Independent variable
- b0 = Intercept
- b1 = Regression coefficient or slope

### Intercept

The intercept represents the predicted value of Y when X equals zero.

### Slope

The slope represents the expected change in Y for a one-unit increase in X.

### Example

Predicting automobile price using highway fuel efficiency.

Only one independent variable is used.

## 5.4 Multiple Linear Regression (MLR)

Multiple Linear Regression uses two or more independent variables to predict a dependent variable.

General equation:

```text
Y = b0 + b1X1 + b2X2 + ... + bnXn
```

Where:

- Y = Predicted outcome
- X1, X2, ... Xn = Independent variables
- b0 = Intercept
- b1, b2, ... bn = Regression coefficients

### Example

Predicting automobile price using:

- Engine size
- Horsepower
- Vehicle weight
- Highway mileage
- Fuel type

### SLR vs MLR

| Feature               | SLR                    | MLR                         |
| --------------------- | ---------------------- | --------------------------- |
| Independent variables | One                    | Two or more                 |
| Model complexity      | Lower                  | Higher                      |
| Equation              | Y = b0 + b1X           | Y = b0 + b1X1 + ...         |
| Application           | One-feature prediction | Multiple-feature prediction |

## 5.5 Polynomial Regression

Polynomial Regression is used to model relationships that are not adequately represented by a straight line.

It introduces higher-degree powers of the independent variable.

General second-degree equation:

```text
Y = b0 + b1X + b2X²
```

Third-degree equation:

```text
Y = b0 + b1X + b2X² + b3X³
```

Polynomial Regression can capture curved relationships.

### Why Use Polynomial Regression?

- Some relationships are non-linear.
- A straight-line model may not represent the data adequately.
- Higher-degree features can help capture curvature.

### Important Consideration

Increasing polynomial degree increases model complexity.

A very complex polynomial model may fit training data well but perform poorly on new data.

## 5.6 Model Fitting

Model fitting means training a model using available observations.

The model estimates its coefficients from the training data.

In Scikit-learn:

```python
model.fit(X, Y)
```

Where:

- X contains independent variables.
- Y contains the target variable.

## 5.7 Prediction

After training a model, we can use it to estimate new values.

Scikit-learn provides:

```python
model.predict(X_new)
```

The model uses the learned relationship to generate predictions.

### Prediction Validation

Predictions must make sense in the real-world context.

For example:

- A predicted vehicle price should be economically reasonable.
- Predictions should not be negative when negative values are impossible.
- Input values should fall within a meaningful range.

A model can produce mathematically valid predictions that are not practically meaningful.

## 5.8 Regression Coefficients

Regression coefficients describe the contribution associated with each independent variable in a fitted model.

For Simple Linear Regression:

- The intercept represents the baseline predicted value.
- The slope represents the expected change in the target for one unit of change in the feature.

In Scikit-learn, coefficients can be inspected using:

```python
model.coef_
```

The intercept can be inspected using:

```python
model.intercept_
```

Coefficient interpretation depends on the model, variable units and other features included.

## 5.9 Feature Scaling

Different independent variables may have different numerical ranges.

Example:

- Age: 20–70
- Income: 10,000–500,000
- Engine Size: 100–500

Feature scaling transforms variables into comparable numerical scales.

It is particularly useful for algorithms that are sensitive to feature magnitude.

### StandardScaler

StandardScaler standardises features using their mean and standard deviation.

The transformation is:

```text
Z = (X - Mean) / Standard Deviation
```

In Scikit-learn:

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)
```

## 5.10 Scikit-learn Pipeline

A Pipeline combines multiple machine learning operations into a single workflow.

Instead of executing every transformation separately, we can organise them sequentially.

Example pipeline:

```text
Input Data
    |
StandardScaler
    |
PolynomialFeatures
    |
LinearRegression
    |
Predicted Output
```

### Why Use a Pipeline?

- Organises multiple modelling steps.
- Reduces repetitive code.
- Provides a consistent transformation sequence.
- Makes model development easier to manage.

### Example

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.linear_model import LinearRegression

Input = [
    ("scale", StandardScaler()),
    ("polynomial", PolynomialFeatures(include_bias=False)),
    ("model", LinearRegression())
]

pipe = Pipeline(Input)
```

## 5.11 Model Evaluation Concepts Introduced in Model Development

Model development includes initial evaluation to understand whether the model represents the data adequately.

The course discusses:

- Regression plots
- Residual plots
- Distribution plots
- Mean Squared Error
- R-squared

### Regression Plot

A regression plot displays observations and a fitted regression line.

It helps identify:

- Positive trends
- Negative trends
- Non-linear behaviour
- General fit of a linear relationship

### Residual Plot

A residual is the difference between the actual value and predicted value.

Formula:

```text
Residual = Actual Value - Predicted Value
```

A residual plot displays residuals against the independent variable or fitted values.

Interpretation:

- Randomly scattered residuals around zero may support a suitable linear model.
- A curved pattern may indicate non-linearity.
- A funnel-shaped pattern may indicate changing error variance.
- Systematic patterns may indicate that the model does not capture important data structure.

### Distribution Plot

A distribution plot helps compare the distribution of actual values and predicted values.

It can reveal differences between the model's predictions and observed outcomes.

## 5.12 Mean Squared Error (MSE)

Mean Squared Error measures the average squared difference between actual and predicted values.

Formula:

```text
MSE = (1/n) × Σ(Actual - Predicted)²
```

Where:

- n = Number of observations
- Actual = Observed values
- Predicted = Model predictions

### Interpretation

- Lower MSE generally indicates smaller prediction errors.
- Higher MSE indicates larger squared prediction errors.
- MSE is expressed in squared units of the target variable.

MSE is sensitive to large errors because the differences are squared.

## 5.13 R-Squared

R-squared measures the proportion of variation in the dependent variable explained by the model.

It is also known as the coefficient of determination.

A higher R-squared generally indicates that the model explains more variation in the target variable.

### Interpretation

| R-squared  | General Interpretation                                              |
| ---------- | ------------------------------------------------------------------- |
| 1.0        | Perfect fit on the evaluated data                                   |
| Close to 1 | High explained variation                                            |
| Close to 0 | Low explained variation                                             |
| Negative   | Model performs worse than predicting the mean on the evaluated data |

An acceptable R-squared value depends on the application and data.

A high R-squared does not automatically mean the model is suitable for prediction.

## 5.14 Comparing SLR and MLR

A Multiple Linear Regression model may achieve a lower training error than a Simple Linear Regression model because it uses additional features.

However, adding more variables does not automatically produce a better model.

The model must also be evaluated using appropriate testing methods.

The same caution applies to Polynomial Regression.

A more complex model can achieve better training performance while having poor generalisation.

## 5.15 Prediction and Decision-Making

The course emphasises that model evaluation should not depend on one numerical score alone.

A reliable assessment should consider:

1. Visualisation.
2. Numerical evaluation measures.
3. Comparison between different models.
4. Whether predictions make practical sense.
5. Whether the input values are realistic.

The analyst should examine model coefficients and predicted values to understand model behaviour.

## 5.16 Important Functions and Attributes

| Function / Attribute   | Purpose                                  |
| ---------------------- | ---------------------------------------- |
| `LinearRegression()`   | Create linear regression model           |
| `fit()`                | Train the model                          |
| `predict()`            | Generate predictions                     |
| `score()`              | Calculate model R-squared for regression |
| `coef_`                | Access regression coefficients           |
| `intercept_`           | Access model intercept                   |
| `StandardScaler()`     | Standardise features                     |
| `PolynomialFeatures()` | Generate polynomial features             |
| `Pipeline()`           | Combine modelling steps                  |

## 5.17 Key Takeaways

- Regression predicts numerical outcomes.
- SLR uses one independent variable.
- MLR uses multiple independent variables.
- Polynomial Regression models curved relationships.
- `fit()` trains a model.
- `predict()` generates predictions.
- Regression coefficients help explain model behaviour.
- StandardScaler standardises numerical features.
- Pipelines combine multiple modelling operations.
- Residual plots help identify model problems.
- MSE measures average squared prediction error.
- R-squared measures explained variation.
- Predictions must be checked for practical reasonableness.
- A higher training score does not guarantee better real-world performance.

## 5.18 Assessment Preparation

1. What is a regression model?
2. What is the dependent variable?
3. What is an independent variable?
4. What is Simple Linear Regression?
5. What is Multiple Linear Regression?
6. What is the difference between SLR and MLR?
7. What is the purpose of the regression coefficient?
8. What is an intercept?
9. What is Polynomial Regression?
10. Why is feature scaling important?
11. What is StandardScaler?
12. What is a Scikit-learn Pipeline?
13. What does `fit()` do?
14. What does `predict()` do?
15. What is a residual?
16. What does a residual plot indicate?
17. What is Mean Squared Error?
18. What is R-squared?
19. Does a higher R-squared always indicate a better predictive model?
20. Why should predictions be checked for practical reasonableness?

---

# 6. Module 05 – Model Evaluation and Refinement

## Source Availability Status

The original Module 05 theory transcripts and lesson summaries were not available in the retrieved Course 07 Theory Chat materials.

The practical learning materials separately identify topics including:

- Training and testing datasets.
- Train-test splitting.
- Ridge Regression.
- Regularisation parameter (alpha).
- Polynomial Ridge Regression.
- Test-set R-squared.

These are practical topics, not a verified replacement for the original Module 05 theory lessons.

**Theory transcript consolidation: Pending source material.**

Do not treat this section as a completed theory summary.

---

# 7. Module 06 – Final Assignment

## Source Availability Status

The original Module 06 theory transcripts and lesson summaries were not available in the retrieved Course 07 Theory Chat materials.

The practical project reference identifies the House Sales in King County dataset and the regression analysis assignment.

However, the original Module 06 theory lessons have not been verified.

**Theory transcript consolidation: Pending source material.**

Do not treat the practical assignment instructions as a substitute for the original theory content.

---

# 8. Essential Python Functions Reference

## Pandas

| Function         | Purpose                         |
| ---------------- | ------------------------------- |
| `read_csv()`     | Import CSV                      |
| `head()`         | Display first rows              |
| `tail()`         | Display last rows               |
| `dtypes`         | Inspect column data types       |
| `info()`         | Inspect DataFrame structure     |
| `describe()`     | Generate descriptive statistics |
| `isnull()`       | Identify missing values         |
| `dropna()`       | Remove missing records          |
| `fillna()`       | Fill missing values             |
| `astype()`       | Convert data types              |
| `value_counts()` | Count unique values             |
| `groupby()`      | Group observations              |
| `pivot_table()`  | Summarise data                  |
| `corr()`         | Calculate correlation           |

## NumPy

| Function   | Purpose                      |
| ---------- | ---------------------------- |
| `mean()`   | Calculate average            |
| `std()`    | Calculate standard deviation |
| `array()`  | Create NumPy array           |
| `arange()` | Generate numerical sequences |

## Matplotlib

| Function    | Purpose             |
| ----------- | ------------------- |
| `plot()`    | Create line plot    |
| `scatter()` | Create scatter plot |
| `hist()`    | Create histogram    |
| `show()`    | Display chart       |

## Seaborn

| Function        | Purpose         |
| --------------- | --------------- |
| `histplot()`    | Histogram       |
| `boxplot()`     | Boxplot         |
| `scatterplot()` | Scatter plot    |
| `regplot()`     | Regression plot |
| `heatmap()`     | Heatmap         |

## Scikit-learn

| Function / Class       | Purpose                   |
| ---------------------- | ------------------------- |
| `LinearRegression()`   | Linear Regression         |
| `StandardScaler()`     | Feature standardisation   |
| `PolynomialFeatures()` | Polynomial transformation |
| `Pipeline()`           | Combine modelling steps   |
| `fit()`                | Train model               |
| `predict()`            | Generate predictions      |
| `score()`              | Calculate model score     |

---

# 9. Important Statistical Concepts

| Concept             | Definition                                                                     |
| ------------------- | ------------------------------------------------------------------------------ |
| Mean                | Arithmetic average                                                             |
| Median              | Middle value                                                                   |
| Mode                | Most frequent value                                                            |
| Variance            | Measure of squared dispersion                                                  |
| Standard Deviation  | Measure of spread                                                              |
| Quartile            | Division of ordered data into four sections                                    |
| IQR                 | Difference between third and first quartiles                                   |
| Correlation         | Measure of association                                                         |
| Pearson Correlation | Measure of linear correlation                                                  |
| P-value             | Probability of observing results at least as extreme under the null hypothesis |
| Null Hypothesis     | Default statistical assumption                                                 |
| Regression          | Statistical modelling of relationships                                         |
| Residual            | Difference between actual and predicted values                                 |
| MSE                 | Average squared prediction error                                               |
| R-squared           | Proportion of variation explained by a regression model                        |

---

# 10. Important Machine Learning Concepts

| Concept               | Explanation                                                         |
| --------------------- | ------------------------------------------------------------------- |
| Feature               | Input variable                                                      |
| Target                | Variable to predict                                                 |
| Training              | Learning model parameters from data                                 |
| Prediction            | Estimating unknown values                                           |
| Regression            | Predicting numerical outcomes                                       |
| Linear Regression     | Modelling linear relationships                                      |
| Multiple Regression   | Using multiple input variables                                      |
| Polynomial Regression | Modelling polynomial relationships                                  |
| Feature Scaling       | Transforming feature scales                                         |
| Standardisation       | Scaling based on mean and standard deviation                        |
| Pipeline              | Sequential combination of processing and modelling steps            |
| Model Evaluation      | Measuring model performance                                         |
| Overfitting           | Model learns training-specific patterns that do not generalise well |
| Underfitting          | Model is too simple to capture important patterns                   |
| Generalisation        | Model performance on unseen data                                    |

---

# 11. Course 07 – Important Revision Questions

## Module 01 – Importing Data Sets

1. What is a dataset?
2. What is a DataFrame?
3. What is Pandas?
4. What is a CSV file?
5. How do you import CSV data?
6. What is the purpose of `header=None`?
7. What is the difference between `head()` and `tail()`?
8. What does `describe()` provide?
9. What is DB-API?
10. What are connection and cursor objects?

## Module 02 – Data Wrangling

1. What is Data Wrangling?
2. What is data preprocessing?
3. How do you identify missing values?
4. What is mean imputation?
5. What is data formatting?
6. Why is data type conversion important?
7. What is normalisation?
8. What is standardisation?
9. What is binning?
10. What is One-Hot Encoding?

## Module 03 – Exploratory Data Analysis

1. What is EDA?
2. What is univariate analysis?
3. What is bivariate analysis?
4. What is multivariate analysis?
5. What are descriptive statistics?
6. What is a frequency distribution?
7. What is a boxplot?
8. What is a scatter plot?
9. What is a correlation matrix?
10. What is Pearson correlation?
11. What is the Chi-Square test?
12. What is the difference between correlation and causation?

## Module 04 – Model Development

1. What is regression?
2. What is Simple Linear Regression?
3. What is Multiple Linear Regression?
4. What is Polynomial Regression?
5. What is a dependent variable?
6. What is an independent variable?
7. What is a regression coefficient?
8. What is feature scaling?
9. What is StandardScaler?
10. What is a Pipeline?
11. What is a residual?
12. What is MSE?
13. What is R-squared?
14. What is the purpose of prediction?
15. Why should predictions be validated?

---

# 12. Final Learning Outcomes

The available theory materials establish the following learning outcomes.

After completing the documented theory sections, learners should understand:

- Data importing and DataFrame fundamentals.
- Initial dataset inspection.
- Descriptive statistics.
- Python database connectivity concepts.
- Data preprocessing and cleaning.
- Missing-value treatment.
- Data formatting and transformation.
- Normalisation and standardisation.
- Binning and One-Hot Encoding.
- Exploratory Data Analysis.
- Frequency distributions.
- Data grouping and pivot tables.
- Data visualisation techniques.
- Correlation and statistical testing.
- Simple and Multiple Linear Regression.
- Polynomial Regression.
- Feature scaling and pipelines.
- Residual analysis.
- MSE and R-squared.
- Prediction and model interpretation.

---

# 13. Study Strategy – Explain → Show → Do → Fix → Master

Use the following learning sequence for each topic.

## Explain

Understand the concept, terminology and purpose.

## Show

Review the instructor's examples and Python syntax.

## Do

Implement the concept in a Jupyter Notebook.

## Fix

Identify errors, understand why they occur and correct them.

## Master

Explain the concept independently and apply it to a new dataset.

---

# 14. Documentation Status

**Course:** IBM Data Analyst Professional Certificate

**Course Number:** 07

**Course Title:** Data Analysis with Python

**Document:** Consolidated Theory Study Notes

**Available Theory Coverage:** Modules 01–04

**Pending Source Verification:** Modules 05–06

**Companion Document:** C07 Practical Study Notes

**Primary Purpose:** Learning, revision, practical preparation and assessment preparation.

**Documentation Principle:** Theory explanations are consolidated from the available Course 07 theory discussions. Missing original lesson material is explicitly identified rather than replaced with unverified course content.

---

\*_End of Course 07 Theory Study_Notes_
