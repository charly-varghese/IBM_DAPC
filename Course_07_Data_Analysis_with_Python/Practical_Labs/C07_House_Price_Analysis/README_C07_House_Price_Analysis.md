# C07 Practical — Data Analytics for House Pricing Dataset

## Project Overview

This practical follows the IBM Data Analyst Professional Certificate, Course 07: **Data Analysis with Python**. The objective is to analyse house sale prices in King County, which includes Seattle, and develop regression models to predict the `price` of a house from selected property features.

The IBM notebook describes homes sold between **May 2014 and May 2015**. The practical is organised into five modules, from importing the dataset through model evaluation and refinement.

## Learning Objectives

By completing the five modules, the learner will practise:

- Importing a CSV dataset into a Pandas DataFrame.
- Inspecting data types and descriptive statistics.
- Removing unnecessary columns and handling missing values.
- Exploring distributions, outliers and relationships between variables.
- Building simple and multiple linear regression models.
- Creating a Scikit-learn pipeline with scaling, polynomial features and linear regression.
- Splitting data into training and testing sets.
- Evaluating Ridge Regression and polynomial Ridge Regression using the test-set R-squared score.

## Dataset

**Dataset name in the IBM lab:** `kc_house_data_NaN.csv`  
**Local filename used by the IBM JupyterLite instructions:** `housing.csv`  
**Target variable:** `price`

**IBM Skills Network source URL:**

```text
https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/FinalModule_Coursera/data/kc_house_data_NaN.csv
```

The dataset includes fields such as:

| Variable | Description |
| -------- | ----------- |

| `id` | House identifier |
| `date` | Date the house was sold |
| `price` | House sale price; prediction target |
| `bedrooms` | Number of bedrooms |
| `bathrooms` | Number of bathrooms |
| `sqft_living` | Interior living area in square feet |
| `sqft_lot` | Lot area in square feet |
| `floors` | Number of floors |
| `waterfront` | Whether the house has a waterfront view |
| `view` | Whether / how the house has been viewed, as represented in the dataset |
| `condition` | Overall condition of the house |
| `grade` | Overall grade under the King County grading system |
| `sqft_above` | Area of the house excluding the basement |
| `sqft_basement` | Basement area |
| `yr_built` | Year built |
| `yr_renovated` | Year renovated |
| `zipcode` | ZIP code |
| `lat` | Latitude |
| `long` | Longitude |
| `sqft_living15` | Living area in 2015, as described in the lab |
| `sqft_lot15` | Lot area in 2015, as described in the lab |

### Important dataset-file check

The CSV separately uploaded during setup is named `kc_house_data.csv`. It contains **21,613 rows and 21 columns**. In that uploaded file, `bedrooms` and `bathrooms` have **zero missing values**.

The IBM lab specifically explains that `bedrooms` and `bathrooms` contain missing values and asks the learner to replace them with their column means. Therefore, the uploaded `kc_house_data.csv` is **not a verified substitute** for the IBM lab file `kc_house_data_NaN.csv`. Use the IBM source file for the practical so that Module 2 follows the supplied instructions and the missing-value exercise can be completed as intended.

## Tools and Libraries

The notebook uses:

- Python
- Pandas (`pandas`) — tabular data loading and manipulation
- NumPy (`numpy`) — numerical operations and missing-value handling
- Matplotlib (`matplotlib.pyplot`) — plotting support
- Seaborn (`seaborn`) — statistical visualisation
- Scikit-learn (`sklearn`) — preprocessing, pipelines and regression models
- Jupyter Notebook — cell-based practical workflow

The IBM notebook imports `Pipeline`, `StandardScaler`, `PolynomialFeatures`, and `LinearRegression`. Module 5 additionally imports `cross_val_score`, `train_test_split`, and `Ridge`.

## Module 1 — Importing Data Sets

### Purpose

Load the King County housing CSV into a Pandas DataFrame and inspect the data.

### Main activities

1. Import the required libraries.
2. Download the IBM lab dataset using the supplied URL.
3. Save the downloaded file locally as `housing.csv` in the notebook's working directory.
4. Load it using `pd.read_csv()`.
5. Display the first five rows using `df.head()`.
6. Complete **Question 1**: display the data type of every column using `df.dtypes`.
7. Review the descriptive summary using `df.describe()`.

### Key concepts

- Python imports
- CSV files
- Pandas DataFrames
- `pd.read_csv()`
- `head()`
- `dtypes`
- `describe()`

### Question 1 deliverable

Code and output showing the data types of all DataFrame columns.

## Module 2 — Data Wrangling

### 1.Purpose

Prepare the dataset for analysis by removing specified columns and addressing missing values.

## Main_activities

1. Complete **Question 2**: drop `id` and `Unnamed: 0` from columns (`axis=1`) using `drop()` with `inplace=True`.
2. Display a statistical summary using `describe()`.
3. Count missing values in `bedrooms` and `bathrooms` using `isnull().sum()`.
4. Calculate the mean of `bedrooms` and replace its missing values using `replace(np.nan, mean)`.
5. Repeat the mean-replacement process for `bathrooms`.
6. Count missing values again to verify the replacements.

### Key_concepts

- DataFrame column removal
- `drop()`
- `axis=1`
- `inplace=True`
- Missing-value detection with `isnull()`
- Mean calculation with `mean()`
- Missing-value replacement with `replace()`
- Validation after cleaning

### Question 2 deliverable

Code and output showing the requested columns dropped and the descriptive statistics of the resulting DataFrame.

## Module 3 — Exploratory Data Analysis (EDA)

### 1.Purpose

Explore the distribution of house features and examine their relationship with house price.

### Main activities and questions

- **Question 3:** Use `value_counts()` to count houses for each unique `floors` value, then use `to_frame()` to convert the result into a DataFrame.
- **Question 4:** Use Seaborn `boxplot()` to compare price outliers for houses with and without a waterfront view.
- **Question 5:** Use Seaborn `regplot()` to examine whether `sqft_above` is positively or negatively correlated with `price`.
- Use Pandas `corr()` on numeric columns to inspect correlations with `price` and identify the feature with the strongest correlation other than `price`.

### Key_concepts

- Frequency counts
- DataFrame conversion
- Boxplots and outliers
- Regression plots
- Correlation
- Numeric-column selection

### Questions 3–5 deliverables

Code and corresponding outputs / visualisations for the floor counts, waterfront price comparison, and `sqft_above` versus `price` relationship.

## Module 4 — Model Development

### 1.Purpose

Build regression models to estimate house prices from property features.

### Supplied demonstration

The notebook fits a `LinearRegression` model using `long` as the feature and `price` as the target, then obtains the model's R-squared score with `score()`.

### Questions

- **Question 6 — Simple Linear Regression:** use `sqft_living` to predict `price`, fit a linear regression model, and calculate R-squared.
- **Question 7 — Multiple Linear Regression:** use the feature list supplied in the notebook:

```python
features = [
    "floors", "waterfront", "lat", "bedrooms", "sqft_basement",
    "view", "bathrooms", "sqft_living15", "sqft_above", "grade",
    "sqft_living"
]
```

Fit a linear regression model using these features to predict `price`, then calculate R-squared.

- **Question 8 — Pipeline:** use the supplied estimator sequence to create a Scikit-learn pipeline 1.containing-
  - `StandardScaler()`
  - `PolynomialFeatures(include_bias=False)`
  - `LinearRegression()`

Fit the pipeline using the `features` list and calculate R-squared.

### Key_concepts

- Feature matrix (`X`) and target (`Y`)
- Simple and multiple linear regression
- Model fitting with `fit()`
- R-squared with `score()`
- Feature scaling
- Polynomial feature generation
- Scikit-learn pipelines

### Questions 6–8 deliverables

Code and R-squared output for each model.

## Module 5 — Model Evaluation and Refinement

### 1.Purpose

Evaluate regression models using separate training and testing datasets, then apply Ridge regularisation.

### 1.Main_activities

1. Import `cross_val_score` and `train_test_split`.
2. Use the Module 4 feature list as `X` and `price` as `Y`.
3. Split the data using:

```python
train_test_split(X, Y, test_size=0.15, random_state=1)
```

4.Display the number of training and test samples.

### 1.Questions

- **Question 9 — Ridge Regression:** create a Ridge regression model with regularisation parameter `alpha=0.1`, fit it on the training data, and calculate R-squared on the test data.
- **Question 10 — Polynomial Ridge Regression:** apply a second-order polynomial transformation to both training and test features, fit a Ridge model with `alpha=0.1` on the transformed training data, and calculate R-squared on the transformed test data.

### Key_concepts

- Training and testing datasets
- `train_test_split()`
- `test_size`
- `random_state`
- Ridge regression
- Regularisation parameter (`alpha`)
- Second-order polynomial transformation
- Test-set R-squared

### Questions 9–10 deliverables

Code and test-set R-squared output for Ridge Regression and second-order Polynomial Ridge Regression.

### Practical Completion Checklist

- [ ] Confirm the correct IBM `kc_house_data_NaN.csv` dataset is being used.
- [ ] Import libraries and load the dataset.
- [ ] Complete Question 1 and save the required output screenshot.
- [ ] Complete Question 2 and save the required output screenshot.
- [ ] Complete Questions 3, 4 and 5 and save the required outputs / plots.
- [ ] Complete Questions 6, 7 and 8 and record the R-squared results.
- [ ] Complete Questions 9 and 10 and record the test-set R-squared results.
- [ ] Save the completed Jupyter notebook (`.ipynb`).
- [ ] Review the notebook from top to bottom to confirm that code cells execute in order.
- [ ] Keep the required screenshots for the IBM final project submission.

## Suggested VS Code Project Structure

```text
C07_House_Price_Analysis/
├── data/
│   └── kc_house_data_NaN.csv
├── notebooks/
│   └── C07_House_Price_Analysis.ipynb
├── outputs/
│   └── charts/
└── README.md
```

Keep the original IBM notebook as a reference. Complete the practical in a working copy so that the original instructions remain unchanged.

## Source and Scope

This README consolidates the structure, instructions, variable descriptions, questions, and workflow present in the uploaded IBM House Sales in King County notebook and the supplied practical screenshots. It is a project guide, not a record of completed results. No model scores, analytical conclusions, or question answers are claimed here; these should be added only after the practical has been executed and verified.
