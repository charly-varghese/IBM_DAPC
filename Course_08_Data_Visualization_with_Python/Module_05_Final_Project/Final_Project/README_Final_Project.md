# IBM Data Visualization with Python – Final Project

## Automobile Sales Analysis & Interactive Dashboard

### Project Overview

This final project demonstrates practical data analysis and visualization skills using Python. The project focuses on automobile sales data to explore sales trends, economic conditions, vehicle-type performance, advertising expenditure, and the impact of recession periods.

The project is divided into two parts:

- **Part 01 – Automobile Sales Analysis:** Exploratory Data Analysis (EDA) and data visualization using Python libraries.
- **Part 02 – Automobile Sales Dashboard:** Development of an interactive dashboard using Plotly and Dash.

---

## Part 01 – Automobile Sales Analysis

### Objective

To analyze automobile sales data and identify patterns and relationships between automobile sales, economic indicators, vehicle types, advertising expenditure, and recession periods.

### Dataset

**Dataset:** Automobile Sales Data  
**Source:** IBM Skills Network – Coursera

The dataset contains the following information:

- Date
- Year
- Month
- Recession
- Consumer Confidence
- Seasonality Weight
- Price
- Advertising Expenditure
- Competition
- GDP
- Growth Rate
- Unemployment Rate
- Automobile Sales
- Vehicle Type
- City

### Tools and Libraries

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Folium

### Analysis and Visualization Tasks

\*_1. Automobile Sales Trends_

- Analyzed yearly automobile sales.
- Examined the relationship between advertising expenditure and automobile sales.
- Compared automobile sales across different vehicle types.

\*_2. Recession and Economic Analysis_

- Compared automobile sales during recession and non-recession periods.
- Analyzed the impact of GDP on automobile sales.
- Examined the relationship between vehicle prices and sales.
- Studied seasonal automobile sales patterns.

\*_3. Advertising and Unemployment Analysis_

- Compared advertising expenditure across vehicle types.
- Analyzed the relationship between unemployment rates and automobile sales.
- Examined vehicle-type sales performance under different economic conditions.

\*_4. Geographical Analysis_

- Analyzed automobile sales across different states.
- Created a geographical sales visualization using Folium and a Choropleth map.

### Key Skills Demonstrated

- Data loading and preprocessing
- Exploratory Data Analysis (EDA)
- Data aggregation and grouping
- Statistical analysis
- Data visualization
- Correlation analysis
- Geospatial data visualization

---

## Part 02 – Automobile Sales Dashboard

### P2_Objective

To develop an interactive automobile sales dashboard using Plotly and Dash, enabling users to explore automobile sales statistics during recession and yearly periods.

### P2_Tools and Libraries

- Python
- Pandas
- Plotly
- Dash
- IBM Skills Network Cloud IDE

### Dashboard Features

The dashboard provides two main statistical views through an interactive dropdown menu.

### 1. Recession Period Statistics

When the user selects **Recession Period Statistics**, the dashboard displays four visualizations:

\*_Chart 1 – Average Automobile Sales Fluctuation over Recession Period_

- Displays average automobile sales by year during recession periods.
- Uses a line chart.

\*_Chart 2 – Average Number of Vehicles Sold by Vehicle Type_

- Compares average automobile sales across vehicle types during recession periods.
- Uses a bar chart.

\*_Chart 3 – Total Advertisement Expenditure Share by Vehicle Type During Recessions_

- Shows the distribution of advertising expenditure across vehicle types.
- Uses a pie chart.

\*_Chart 4 – Effect of Unemployment Rate on Vehicle Type and Sales_

- Examines average automobile sales by vehicle type, with unemployment rate represented through colour.
- Uses a bar chart.

### 2. Yearly Statistics

When the user selects **Yearly Statistics**, the dashboard displays four visualizations:

\*_Chart 1 – Yearly Automobile Sales_

- Shows average automobile sales across the available years.
- Uses a line chart.

\*_Chart 2 – Total Monthly Automobile Sales_

- Displays total automobile sales by month for the selected year.
- Uses a line chart.

\*_Chart 3 – Average Vehicles Sold by Vehicle Type_

- Compares average automobile sales across vehicle types for the selected year.
- Uses a bar chart.

\*_Chart 4 – Total Advertisement Expenditure by Vehicle Type_

- Shows the distribution of advertising expenditure across vehicle types for the selected year.
- Uses a pie chart.

### Interactive Features

- Statistics selection through a dropdown menu.
- Year selection for yearly analysis.
- Dynamic dashboard updates using Dash callbacks.
- Automatic disabling of the year dropdown when Recession Period Statistics is selected.
- Interactive Plotly visualizations.

---

## Project Structure

````text
IBM_Data_Visualization_with_Python/
│
├── Part_01_Automobile_Sales_Analysis/
│   ├── Automobile_Sales_Analysis.ipynb
│   └── README.md
│
├── Part_02_Automobile_Sales_Dashboard/
│   ├── DV0101EN-Final-Assign-Part-2-Questions.py
│   ├── RecessionReportgraphs.png
│   └── README.md
│
└── README_Final_Project.md
## 5. Running the Dashboard

### Step 1 – Install Required Libraries

```bash
pip install pandas plotly dash
````

### Step 2 – Run the Python Application

```bash
python3 DV0101EN-Final-Assign-Part-2-Questions.py
```

### Step 3 – Open the Dashboard

The Dash application runs on port `8050` by default.

```text
http://127.0.0.1:8050/
```

In the IBM Skills Network Cloud IDE, use the **Launch Application** option and enter port `8050` to access the dashboard.

---

## 6. Learning Outcomes

Through this project, the following skills were developed:

- Applied Python for data analysis and visualization.
- Used Pandas for data manipulation and aggregation.
- Created statistical and analytical visualizations using Matplotlib and Seaborn.
- Developed geographical visualizations using Folium.
- Created interactive charts using Plotly.
- Built an interactive web dashboard using Dash.
- Implemented dynamic dashboard functionality using callbacks.
- Communicated analytical findings through visual storytelling.

---

## 7. Conclusion

This final project integrates data analysis, statistical exploration, visualization, and interactive dashboard development.

Part 01 demonstrates the ability to explore and interpret automobile sales data using Python visualization libraries.

Part 02 extends the analysis into an interactive dashboard, allowing users to explore automobile sales performance under different economic conditions and across selected years.

Together, both parts demonstrate practical data analytics and visualization skills developed through the **IBM Data Analyst Professional Certificate – Data Visualization with Python** course.

---

## 8. Project Information

| Detail | Information |
| ------ | ----------- |

| Project | Automobile Sales Analysis & Interactive Dashboard |
| Course | Data Visualization with Python |
| Program | IBM Data Analyst Professional Certificate |
| Platform | Coursera / IBM Skills Network |
| Programming Language | Python |
| Author | Charly Varghese. |
:::
