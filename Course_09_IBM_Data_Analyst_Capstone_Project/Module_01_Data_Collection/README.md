# Module 01 – Data Collection

## IBM Data Analyst Professional Certificate

\*_Course 09: IBM Data Analyst Capstone Project_

---

### 1.Module Overview

This module focuses on collecting, accessing, and exploring data from different sources using APIs and Web Scraping techniques.

Data collection is an essential stage of the data analytics lifecycle. Before performing data cleaning, analysis, and visualization, a data analyst must understand how to retrieve data from external sources, work with structured and unstructured data, and prepare datasets for further analysis.

Throughout this module, five practical labs introduce API concepts, data extraction using APIs, web scraping techniques, and exploratory dataset inspection using Python.

## 2. Learning Objectives

By completing this module, the following skills and concepts were covered:

- Understand how APIs provide access to external data.
- Review API requests and responses.
- Collect data from APIs using Python.
- Understand the fundamentals of Web Scraping.
- Extract information from HTML pages using Python.
- Work with JSON, CSV, and Excel data files.
- Load datasets into Pandas DataFrames.
- Inspect dataset dimensions, columns, and data types.
- Perform basic exploratory data inspection.

## 3. Lab Activities

### Lab 01 – Review of Accessing APIs

**Folder:** `Lab_01_Review_API_Access`

**Objective:**

Review the fundamentals of accessing data through Application Programming Interfaces (APIs).

**Key Concepts:**

- Introduction to APIs
- API endpoints
- HTTP requests
- API responses
- Accessing external data programmatically
- Understanding API response structures

**Practical Work:**

Reviewed API access concepts and examined the supporting examples provided in the lab.

**Files:**

- `Lab_01_Review_API_Access.ipynb`
- `Example1.txt`
- `image.png`

**Learning Outcome:**

Developed an understanding of how APIs enable applications and data analysts to retrieve information from external data sources.

---

### Lab 02 – Collecting Data Using APIs

**Folder:** `Lab_02_Collecting_Data_Using_APIs`

**Objective:**

Retrieve and collect data from APIs using Python.

**Key Concepts:**

- API-based data collection
- API requests and responses
- JSON data structure
- Extracting information from API responses
- Processing collected data
- Exporting data into structured file formats

**Practical Work:**

- Accessed API-based data sources.
- Collected job-related information using APIs.
- Worked with JSON responses.
- Processed the collected job-posting data.
- Saved collected information in structured formats.

**Files and Outputs:**

- `Jobs_API.ipynb`
- `Lab2_Collecting_job_data_using_APIs-Lab.ipynb`
- `jobs.json`
- `job-postings.xlsx`
- `outputs/`

**Learning Outcome:**

Gained practical experience in collecting external data through APIs and working with JSON and Excel files for further analysis.

---

### Lab 03 – Review of Web Scraping

**Folder:** `Lab_03_Review_Web_Scraping`

**Objective:**

Understand the fundamentals of Web Scraping and how information can be extracted from web pages.

**Key Concepts:**

- Introduction to Web Scraping
- HTML structure
- HTML tags and elements
- HTML tables
- Extracting information from web pages
- BeautifulSoup library
- Understanding webpage content

**Practical Work:**

Reviewed the process of extracting information from HTML content and examined how web page elements can be accessed programmatically.

**File:**

- `Web-Scraping-Review-Lab.ipynb`

**Learning Outcome:**

Developed an understanding of HTML structures and the basic techniques used to extract information from websites.

---

### Lab 04 – Collecting Data Using Web Scraping

**Folder:** `Lab_04_Collecting_Data_Using_Web_Scraping`

**Objective:**

Extract structured information from web pages using Python and BeautifulSoup.

**Key Concepts:**

- Web Scraping with Python
- BeautifulSoup
- HTML parsing
- Extracting HTML table data
- Identifying table headers and rows
- Data extraction and transformation
- Exporting scraped data to CSV

**Practical Work:**

- Retrieved webpage content.
- Parsed HTML using BeautifulSoup.
- Located and extracted information from an HTML table.
- Extracted programming language and salary information.
- Organized the extracted information into structured records.
- Removed the unwanted header record from the extracted data.
- Exported the final dataset into a CSV file.

**Files and Outputs:**

- `Web-Scraping-Lab.ipynb`
- `popular-languages.csv`

**Final Dataset:**

The CSV file contains 10 programming language records with their corresponding average salaries.

**Learning Outcome:**

Gained hands-on experience in extracting tabular information from websites and converting web content into structured datasets suitable for analysis.

---

### Lab 05 – Exploring the Dataset

**Folder:** `Lab_05_Exploring_the_Dataset`

**Objective:**

Load and perform initial exploration of a dataset using Python and Pandas.

**Key Concepts:**

- Importing datasets
- Pandas DataFrames
- Dataset inspection
- Rows and columns
- Data types
- DataFrame dimensions
- Missing and non-numeric values
- Numeric data conversion
- Descriptive exploration
- Unique value analysis

**Practical Work:**

Loaded the Stack Overflow Developer Survey dataset into a Pandas DataFrame and performed the following exploratory operations:

| Operation | Python Command |
| --------- | -------------- |

| Load dataset | `pd.read_csv(file_path)` |
| Display first records | `df.head()` |
| Check number of rows | `df.shape[0]` |
| Check number of columns | `df.shape[1]` |
| Inspect data types | `df.dtypes` |
| Calculate mean age | `df['Age_numeric'].mean()` |
| Count unique countries | `df['Country'].nunique()` |

_Note: `Age_numeric` refers to the numeric age column created during the practical exercise._

**Files and Dataset:**

- `M1ExploreDataSet-lab_V2.ipynb`
- `stackoverflow_survey.csv`
- `dataset/`

**Learning Outcome:**

Developed the ability to load datasets into Pandas, inspect their structure, examine data types, and perform basic exploratory analysis before proceeding to data wrangling and deeper analysis.

---

## 4. Tools and Technologies Used

| Tool / Technology | Purpose |
| ----------------- | ------- |

| Python | Programming and data collection |
| Jupyter Notebook | Interactive coding and practical exercises |
| Pandas | Data loading and exploration |
| Requests | Accessing web resources and APIs |
| BeautifulSoup | HTML parsing and web scraping |
| APIs | Retrieving external data |
| HTML | Understanding webpage structure |
| JSON | Handling API response data |
| CSV | Storing structured datasets |
| Excel | Working with collected data |

## 5. Key Skills Acquired

After completing all five labs, the following practical skills were developed:

1. Understanding API-based data access.
2. Retrieving data from external sources using Python.
3. Working with JSON API responses.
4. Understanding HTML page structures.
5. Extracting information using BeautifulSoup.
6. Collecting tabular information through Web Scraping.
7. Exporting extracted data into CSV and Excel formats.
8. Loading datasets using Pandas.
9. Inspecting DataFrame dimensions and data types.
10. Performing basic exploratory data analysis.

## 6. Module Completion Summary

| Lab | Topic | Status |
| --- | ----- | ------ |

| Lab 01 | Review of Accessing APIs | Completed |
| Lab 02 | Collecting Data Using APIs | Completed |
| Lab 03 | Review of Web Scraping | Completed |
| Lab 04 | Collecting Data Using Web Scraping | Completed |
| Lab 05 | Exploring the Dataset | Completed |

\*_Overall Status: Module 01 – Completed_

## 7. Key Takeaways

This module established the practical foundation for data collection in Python.

The exercises demonstrated two important approaches to acquiring external data:

- **API-based Data Collection:** Retrieving data through structured API requests and processing API responses.
- **Web Scraping:** Extracting information directly from webpage content using HTML parsing techniques.

The module also introduced initial dataset exploration using Pandas, helping establish the foundation for subsequent data preparation, analysis, and visualization tasks.

## 8. Connection to the Next Module

The data collected and explored in this module provides the foundation for subsequent stages of the IBM Data Analyst Capstone Project.

The next stages will build on these skills through data preparation, cleaning, analysis, and visualization.

---

**Course:** IBM Data Analyst Professional Certificate  
**Project:** IBM Data Analyst Capstone Project  
**Module:** 01 – Data Collection  
**Status:** Completed  
**Repository:** [IBM_DAPC](https://github.com/charly-varghese/IBM_DAPC)
