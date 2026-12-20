import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Dataset path
SCRIPT_DIR = Path(__file__).resolve().parent

file_path = SCRIPT_DIR.parent.parent / "data" / "automobile_sales.csv"

# Load dataset
df = pd.read_csv(file_path)

# Dataset verification
print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

import matplotlib.pyplot as plt

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Group data by Year and calculate average sales
df_line = df.groupby("Year")["Automobile_Sales"].mean()

# Create line chart
plt.figure(figsize=(10, 6))

df_line.plot(kind="line", marker="o")

plt.xlabel("Year")
plt.ylabel("Average Automobile Sales")
plt.title("Average Automobile Sales – Year-wise Trend")

plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(14, 7))

df_line.plot(kind="line", marker="o")

# Display all available years
years = sorted(df["Year"].unique())
plt.xticks(years, rotation=75)

plt.xlabel("Year")
plt.ylabel("Average Automobile Sales")
plt.title("Automobile Sales during Recession")

# Annotate two recession periods
recession_annotations = {1982: "1981–82 Recession", 2008: "2007–09 Recession"}

for year, label in recession_annotations.items():
    if year in df_line.index:
        plt.annotate(
            label,
            xy=(year, df_line.loc[year]),
            xytext=(year, df_line.max() * 1.12),
            arrowprops=dict(arrowstyle="->"),
            ha="center",
        )

plt.ylim(0, df_line.max() * 1.3)
plt.legend(["Average Automobile Sales"])
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    "../outputs/charts/task_1_1_automobile_sales.png", dpi=300, bbox_inches="tight"
)

plt.show()


# =====================================================
# TASK 1.2
# Advertising Expenditure vs Automobile Sales
# Non-Recession Periods
# =====================================================

# Filter non-recession data
non_rec_data = df[df["Recession"] == 0]

# Group by Year and calculate average values
advertising_sales = (
    non_rec_data.groupby("Year")[["Automobile_Sales", "Advertising_Expenditure"]]
    .mean()
    .reset_index()
)

# Display aggregated data
print("\nTask 1.2 - Yearly Advertising and Sales:")
print(advertising_sales.head())

# Create visualization
plt.figure(figsize=(12, 6))

sns.lineplot(
    data=advertising_sales,
    x="Year",
    y="Automobile_Sales",
    label="Average Automobile Sales",
    color="green",
    marker="o",
)

sns.lineplot(
    data=advertising_sales,
    x="Year",
    y="Advertising_Expenditure",
    label="Average Advertising Expenditure",
    color="blue",
    linestyle="--",
    marker="s",
)

plt.xlabel("Year")
plt.ylabel("Average Value")
plt.title("Advertising Expenditure vs Automobile Sales " "during Non-Recession Periods")

plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    "../outputs/charts/task_1_2_advertising_vs_sales.png", dpi=300, bbox_inches="tight"
)

plt.show()


# =====================================================
# TASK 1.3
# Vehicle Type-wise Automobile Sales Comparison
# Recession vs Non-Recession
# =====================================================

# Create a readable recession label
df["Recession_Label"] = df["Recession"].map({0: "Non-Recession", 1: "Recession"})

# -----------------------------------------------------
# Chart 1: Overall Average Automobile Sales
# -----------------------------------------------------

overall_sales = df.groupby("Recession_Label")["Automobile_Sales"].mean().reset_index()

plt.figure(figsize=(9, 6))

sns.barplot(
    data=overall_sales,
    x="Recession_Label",
    y="Automobile_Sales",
    hue="Recession_Label",
    legend=False,
)

plt.xlabel("Economic Condition")
plt.ylabel("Average Automobile Sales")
plt.title("Average Automobile Sales during Recession and Non-Recession")
plt.tight_layout()

plt.savefig(
    "../outputs/charts/task_1_3_overall_sales.png", dpi=300, bbox_inches="tight"
)

plt.show()


# -----------------------------------------------------
# Chart 2: Vehicle Type-wise Average Automobile Sales
# -----------------------------------------------------

vehicle_sales = (
    df.groupby(["Recession_Label", "Vehicle_Type"])["Automobile_Sales"]
    .mean()
    .reset_index()
)

plt.figure(figsize=(12, 7))

sns.barplot(
    data=vehicle_sales, x="Vehicle_Type", y="Automobile_Sales", hue="Recession_Label"
)

plt.xlabel("Vehicle Type")
plt.ylabel("Average Automobile Sales")
plt.title("Vehicle-Wise Sales during Recession and Non-Recession Periods")
plt.xticks(rotation=15)
plt.legend(title="Economic Condition")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "../outputs/charts/task_1_3_vehicle_wise_sales.png", dpi=300, bbox_inches="tight"
)

plt.show()


# Display aggregated results
print("\nTask 1.3 - Overall Average Sales:")
print(overall_sales)

print("\nTask 1.3 - Vehicle-wise Average Sales:")
print(vehicle_sales)


# =====================================================
# TASK 1.4
# GDP Variation during Recession and Non-Recession
# =====================================================

# Create separate DataFrames
rec_data = df[df["Recession"] == 1]
non_rec_data = df[df["Recession"] == 0]

# Create figure
fig = plt.figure(figsize=(14, 6))

# Subplot 1: GDP during Recession
ax0 = fig.add_subplot(1, 2, 1)

sns.lineplot(x="Year", y="GDP", data=rec_data, label="Recession", ax=ax0)

ax0.set_xlabel("Year")
ax0.set_ylabel("GDP")
ax0.set_title("GDP Variation during Recession Period")
ax0.legend()
ax0.grid(True, alpha=0.3)

# Subplot 2: GDP during Non-Recession
ax1 = fig.add_subplot(1, 2, 2)

sns.lineplot(x="Year", y="GDP", data=non_rec_data, label="Non-Recession", ax=ax1)

ax1.set_xlabel("Year")
ax1.set_ylabel("GDP")
ax1.set_title("GDP Variation during Non-Recession Period")
ax1.legend()
ax1.grid(True, alpha=0.3)

# Adjust layout
plt.tight_layout()

# Save chart
plt.savefig(
    "../outputs/charts/task_1_4_gdp_variation.png", dpi=300, bbox_inches="tight"
)

plt.show()


# =====================================================
# TASK 1.5
# Impact of Seasonality on Automobile Sales
# Non-Recession Periods Only
# =====================================================

# Define chronological month order
month_order = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
]

# Filter non-recession data
non_rec_data = df[df["Recession"] == 0].copy()

# Set chronological month order
non_rec_data["Month"] = pd.Categorical(
    non_rec_data["Month"], categories=month_order, ordered=True
)

# Calculate monthly average sales and seasonality weight
seasonality_data = (
    non_rec_data.groupby("Month", observed=True)[
        ["Automobile_Sales", "Seasonality_Weight"]
    ]
    .mean()
    .reset_index()
)

print("\nTask 1.5 - Non-Recession Monthly Analysis:")
print(seasonality_data)

# Create bubble plot
plt.figure(figsize=(12, 7))

plt.scatter(
    x=seasonality_data["Month"].astype(str),
    y=seasonality_data["Automobile_Sales"],
    s=seasonality_data["Seasonality_Weight"] * 1000,
    alpha=0.6,
    edgecolors="black",
)

plt.xlabel("Month")
plt.ylabel("Average Automobile Sales")
plt.title("Seasonality impact on Automobile Sales")

plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    "../outputs/charts/task_1_5_seasonality_bubble_plot.png",
    dpi=300,
    bbox_inches="tight",
)

plt.show()


# =====================================================
# TASK 1.6 - SCATTER PLOT 1
# Consumer Confidence vs Automobile Sales
# During Recession
# =====================================================

# Filter recession data
rec_data = df[df["Recession"] == 1]

plt.figure(figsize=(10, 6))

plt.scatter(
    rec_data["Consumer_Confidence"],
    rec_data["Automobile_Sales"],
    alpha=0.6,
    edgecolors="black",
)

plt.xlabel("Consumer Confidence")
plt.ylabel("Automobile Sales")

plt.title("Consumer Confidence and Automobile Sales during Recessions")

plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    "../outputs/charts/task_1_6_consumer_confidence_vs_sales.png",
    dpi=300,
    bbox_inches="tight",
)

plt.show()


# =====================================================
# TASK 1.6 - SCATTER PLOT 2
# Vehicle Price vs Automobile Sales
# During Recession
# =====================================================

plt.figure(figsize=(10, 6))

plt.scatter(
    rec_data["Price"], rec_data["Automobile_Sales"], alpha=0.6, edgecolors="black"
)

plt.xlabel("Average Vehicle Price")
plt.ylabel("Automobile Sales")

plt.title("Relationship between Vehicle Price and Sales during Recessions")

plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    "../outputs/charts/task_1_6_vehicle_price_vs_sales.png",
    dpi=300,
    bbox_inches="tight",
)

plt.show()


# =====================================================
# TASK 1.7
# Advertising Expenditure during Recession
# and Non-Recession Periods
# =====================================================

# Calculate total advertising expenditure
advertising_by_period = (
    df.groupby("Recession")["Advertising_Expenditure"].sum().reindex([1, 0])
)

# Define labels
labels = ["Recession", "Non-Recession"]

# Display totals
print("\nTask 1.7 - Advertising Expenditure:")
print(advertising_by_period)

# Create pie chart
plt.figure(figsize=(8, 8))

plt.pie(
    advertising_by_period.values,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90,
    explode=(0.05, 0),
    shadow=True,
)

plt.title("Advertising Expenditure during Recession " "and Non-Recession Periods")

plt.axis("equal")
plt.tight_layout()

# Save chart
plt.savefig(
    "../outputs/charts/task_1_7_advertising_expenditure_pie.png",
    dpi=300,
    bbox_inches="tight",
)

plt.show()


# =====================================================
# TASK 1.8
# Advertising Expenditure by Vehicle Type
# During Recession
# =====================================================

# Filter recession data
rec_data = df[df["Recession"] == 1]

# Calculate total advertising expenditure
# for each vehicle type
advertising_by_vehicle = (
    rec_data.groupby("Vehicle_Type")["Advertising_Expenditure"]
    .sum()
    .sort_values(ascending=False)
)

# Display aggregated results
print("\nTask 1.8 - Advertising Expenditure by Vehicle Type:")
print(advertising_by_vehicle)

# Create pie chart
plt.figure(figsize=(9, 9))

plt.pie(
    advertising_by_vehicle.values,
    labels=advertising_by_vehicle.index,
    autopct="%1.1f%%",
    startangle=90,
)

plt.title("Total Advertising Expenditure by Vehicle Type during Recession")

plt.axis("equal")
plt.tight_layout()

# Save chart
plt.savefig(
    "../outputs/charts/task_1_8_advertising_by_vehicle_type.png",
    dpi=300,
    bbox_inches="tight",
)

plt.show()


# =====================================================
# TASK 1.9
# Effect of Unemployment Rate on Vehicle Type and Sales
# During Recession
# =====================================================

# Filter recession data
rec_data = df[df["Recession"] == 1].copy()

# Create line plot
plt.figure(figsize=(12, 7))

sns.lineplot(
    data=rec_data,
    x="unemployment_rate",
    y="Automobile_Sales",
    hue="Vehicle_Type",
    marker="o",
    errorbar=None,
)

# Add labels and title
plt.xlabel("Unemployment Rate")
plt.ylabel("Automobile Sales")

plt.title("Effect of Unemployment Rate on Vehicle Type and Sales")

plt.legend(title="Vehicle Type", bbox_to_anchor=(1.05, 1), loc="upper left")

plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save chart
plt.savefig(
    "../outputs/charts/task_1_9_unemployment_vehicle_sales.png",
    dpi=300,
    bbox_inches="tight",
)

plt.show()


# =====================================================
# OPTIONAL TASK 1.10
# Automobile Sales Choropleth Map
# During Recession
# =====================================================

import requests
import folium

# Filter recession data
rec_data = df[df["Recession"] == 1].copy()

# Calculate total automobile sales by state
state_sales = rec_data.groupby("City")["Automobile_Sales"].sum().reset_index()

state_sales.rename(columns={"City": "State"}, inplace=True)

print("\nTask 1.10 - Automobile Sales by State:")
print(state_sales.sort_values(by="Automobile_Sales", ascending=False))

# Download US States GeoJSON
geojson_url = (
    "https://raw.githubusercontent.com/"
    "PublicaMundi/MappingAPI/master/data/geojson/us-states.json"
)

response = requests.get(geojson_url, timeout=30)
response.raise_for_status()

geojson_data = response.json()

# Create map
us_map = folium.Map(location=[37.8, -96], zoom_start=4, tiles=None)

folium.TileLayer(
    tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
    attr="Tiles © Esri",
    name="Esri World Street Map",
    overlay=False,
    control=True,
).add_to(us_map)

# Create Choropleth layer
folium.Choropleth(
    geo_data=geojson_data,
    data=state_sales,
    columns=["State", "Automobile_Sales"],
    key_on="feature.properties.name",
    fill_color="YlOrRd",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Total Automobile Sales during Recession",
).add_to(us_map)

# Add state labels and sales information
folium.GeoJson(
    geojson_data, tooltip=folium.GeoJsonTooltip(fields=["name"], aliases=["State:"])
).add_to(us_map)

# Save interactive map
us_map.save("../outputs/charts/task_1_10_us_automobile_sales_map.html")

print("\nChoropleth map saved successfully.")

# Display map in supported notebook environments
us_map
