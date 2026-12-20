# Australia Wildfire Analysis & Interactive Dashboard

## IBM Data Visualization with Python – Module 05 Practice Project

## 1. Project Overview

This practice project focuses on analyzing wildfire activities across Australia using historical wildfire data from 2005 onwards.

The project is divided into two parts:

- **Part 1 – Analyzing the Wildfire Activities in Australia:** Data analysis and visualization using Pandas, Matplotlib, Seaborn, and Folium.
- **Part 2 – Creating an Interactive Wildfire Dashboard:** Interactive data visualization using Plotly and Dash, allowing users to explore wildfire information by selecting a region and year.

The objective is to identify patterns, understand wildfire distribution across Australian regions, and present meaningful insights through visualizations and an interactive dashboard.

## 2. Project Objectives

### Part 1 – Wildfire Data Analysis

- Analyze changes in estimated fire area over time.
- Explore monthly wildfire activity.
- Compare estimated fire brightness across regions.
- Examine the regional distribution of fire pixels.
- Understand the distribution of fire brightness.
- Investigate the relationship between fire radiative power and confidence levels.
- Visualize wildfire-affected regions on a map of Australia.

### Part 2 – Interactive Dashboard

- Develop an interactive dashboard using Dash and Plotly.
- Allow users to select an Australian region.
- Allow users to select a year.
- Display monthly average estimated fire area using a pie chart.
- Display monthly average pixel count using a bar chart.
- Update both charts dynamically based on user selections.

## 3. Dataset Description

**Dataset:** `Historical_Wildfires.csv`

The dataset contains historical wildfire activity information for seven regions of Australia.

| Dataset Information | Details         |
| ------------------- | --------------- |
| Total Records       | 26,406          |
| Total Columns       | 10              |
| Starting Date       | 1 January 2005  |
| Ending Date         | 31 October 2020 |
| Regions             | 7               |
| Data Format         | CSV             |

### Dataset Variables

| Column                              | Description                                                         |
| ----------------------------------- | ------------------------------------------------------------------- |
| Region                              | Australian region                                                   |
| Date                                | Date of wildfire observation                                        |
| Estimated_fire_area                 | Estimated daily fire area in km²                                    |
| Mean_estimated_fire_brightness      | Mean estimated fire brightness in Kelvin                            |
| Mean_estimated_fire_radiative_power | Mean estimated fire radiative power in megawatts                    |
| Mean_confidence                     | Mean confidence level                                               |
| Std_confidence                      | Standard deviation of confidence                                    |
| Var_confidence                      | Variance of confidence                                              |
| Count                               | Number of pixels associated with presumed vegetation fires          |
| Replaced                            | Indicates whether data has been replaced with standard-quality data |

### Australian Regions

- NSW – New South Wales
- NT – Northern Territory
- QL – Queensland
- SA – South Australia
- TA – Tasmania
- VI – Victoria
- WA – Western Australia

## 4. Technologies and Libraries

The project uses the following technologies:

| Technology | Purpose                                 |
| ---------- | --------------------------------------- |
| Python     | Programming and data analysis           |
| Pandas     | Data loading, cleaning and manipulation |
| Matplotlib | Data visualization                      |
| Seaborn    | Statistical visualization               |
| Folium     | Geospatial mapping                      |
| Plotly     | Interactive charts                      |
| Dash       | Interactive dashboard development       |

Additional tools:

- Visual Studio Code
- Python Virtual Environment (`.venv`)
- Git and GitHub

## 5. Part 1 – Analyzing Wildfire Activities in Australia

**Script:** `Part_01_Wildfire_Analysis/scripts/wildfire_analysis.py`

This section explores wildfire activity using statistical analysis and visualization techniques.

### Tasks and Visualizations

| Task | Analysis / Visualization                                                 | Library             |
| ---- | ------------------------------------------------------------------------ | ------------------- |
| 1.1  | Change in average estimated fire area over time – Line Chart             | Pandas / Matplotlib |
| 1.2  | Estimated fire area over month – Line Chart                              | Pandas / Matplotlib |
| 1.3  | Distribution of mean estimated fire brightness across regions – Bar Plot | Seaborn             |
| 1.4  | Regional distribution of fire pixels – Pie Chart                         | Matplotlib          |
| 1.5  | Customized percentage distribution of fire pixels – Pie Chart            | Matplotlib          |
| 1.6  | Distribution of mean estimated fire brightness – Histogram               | Matplotlib          |
| 1.7  | Distribution of fire brightness across regions – Histogram with Hue      | Seaborn             |
| 1.8  | Mean fire radiative power vs. mean confidence – Scatter Plot             | Matplotlib          |
| 1.9  | Mapping wildfire-affected regions of Australia                           | Folium              |

### Key Analytical Findings

- The dataset contains wildfire observations across seven Australian regions.
- The regional pixel distribution shows substantial variation between regions.
- The Pearson correlation between mean estimated fire radiative power and mean confidence was approximately **0.4523**.
- The Folium map successfully displays regional markers on an Australia map using Esri map tiles.

### Outputs

Generated visualizations and map files are organized under:

- `Part_01_Wildfire_Analysis/outputs/charts/`
- `Part_01_Wildfire_Analysis/outputs/maps/`

The interactive geographical map is saved as:

`australia_wildfire_regions.html`

## 6. Part 2 – Interactive Wildfire Dashboard

**Script:** `Part_02_Wildfire_Dashboard/scripts/Dash_wildfire.py`

This section develops an interactive dashboard using Plotly and Dash.

### Dashboard Features

\*_1. Dashboard Title_

Australia Wildfire Dashboard

\*_2. Region Selection_

Users can select any of the seven Australian regions through Dash RadioItems.

\*_3. Year Selection_

Users can select a year from 2005 to 2020 using a dropdown component.

\*_4. Pie Chart_

Displays the monthly average estimated fire area for the selected region and year.

\*_5. Bar Chart_

Displays the monthly average count of pixels for presumed vegetation fires for the selected region and year.

### Interactive Components

| Component | Dash Element | Component ID |
| --------- | ------------ | ------------ |

| Region Selection | RadioItems | `region` |
| Year Selection | Dropdown | `year` |
| Pie Chart Output | HTML Div | `plot1` |
| Bar Chart Output | HTML Div | `plot2` |

### Callback Function

The dashboard uses a Dash callback function:

`reg_year_display(input_region, input_year)`

The callback:

1. Receives the selected region and year.
2. Filters the wildfire dataset.
3. Calculates monthly average estimated fire area.
4. Generates a Plotly pie chart.
5. Calculates monthly average pixel count.
6. Generates a Plotly bar chart.
7. Updates both dashboard outputs dynamically.

### Dashboard Verification

The dashboard was successfully tested using:

- Year selection: 2005, 2010 and 2020.
- Region selection: NSW and QL.
- Dynamic updates of both charts when the selected year or region changes.

**Note:** The dataset contains observations only up to 31 October 2020. Therefore, 2020 represents partial-year data.

### Dashboard Screenshots

Screenshots are stored in:

`Part_02_Wildfire_Dashboard/outputs/screenshots/`

## 7. Project Structure

```text
Module_05_Final_Project/
│
├── README_Practice_Project.md
│
├── data/
│   └── Historical_Wildfires.csv
│
├── Part_01_Wildfire_Analysis/
│   ├── notebooks/
│   ├── scripts/
│   │   └── wildfire_analysis.py
│   │
│   └── outputs/
│       ├── charts/
│       └── maps/
│           └── australia_wildfire_regions.html
│
└── Part_02_Wildfire_Dashboard/
    ├── scripts/
    │   └── Dash_wildfire.py
    │
    └── outputs/
        └── screenshots/
```

## 8. Installation and Setup

### Step 1 – Clone the Repository

```bash
git clone https://github.com/charly-varghese/IBM_DAPC.git
```

### Step 2 – Navigate to the Project Directory

```bash
cd IBM_DAPC
```

### Step 3 – Install Required Libraries

Activate the existing Python virtual environment and install the required libraries if they are not already installed.

```bash
pip install pandas matplotlib seaborn folium plotly dash
```

## 9. How to Run the Project

### Part 1 – Run Wildfire Analysis

Navigate to the Part 1 scripts folder:

```powershell
cd "Course_08_Data_Visualization_with_Python/Module_05_Final_Project/Part_01_Wildfire_Analysis/scripts"
```

Run:

```bash
python wildfire_analysis.py
```

The script performs data analysis and generates the visualizations and geographical map.

### Part 2 – Run Interactive Dashboard

Navigate to the Part 2 scripts folder:

```powershell
cd "Course_08_Data_Visualization_with_Python/Module_05_Final_Project/
```
