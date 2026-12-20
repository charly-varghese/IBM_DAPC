import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium
from pathlib import Path

# Dataset path
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = BASE_DIR / "data" / "Historical_Wildfires.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

# Initial inspection
print("Dataset loaded successfully!")
print("Dataset Shape:", df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nColumn Information:")
print(df.info())

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Verify Date conversion
print("\nDate Data Type:")
print(df["Date"].dtype)

print("\nDate Range:")
print(df["Date"].min(), "to", df["Date"].max())

# Sort data by Date
df = df.sort_values(by="Date")

# Calculate average estimated fire area by date
df_new = df.groupby("Date")["Estimated_fire_area"].mean().reset_index()

# Create Line Chart
df_new.plot(
    x="Date",
    y="Estimated_fire_area",
    kind="line",
    figsize=(15, 6),
    title="Average Estimated Fire Area over Time",
)

# Customize chart
plt.xlabel("Date")
plt.ylabel("Average Estimated Fire Area (km²)")
plt.grid(True)
plt.tight_layout()

# Display chart

# Extract Year and Month from Date
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month

# Calculate average estimated fire area by year and month
monthly_fire = df.groupby(["Year", "Month"])["Estimated_fire_area"].mean().reset_index()

# Verify monthly data
print("\nMonthly Average Estimated Fire Area:")
print(monthly_fire.head(15))

# Plot Estimated Fire Area over Month
plt.figure(figsize=(12, 6))

for year in monthly_fire["Year"].unique():
    yearly_data = monthly_fire[monthly_fire["Year"] == year]

    plt.plot(yearly_data["Month"], yearly_data["Estimated_fire_area"], label=year)

plt.title("Estimated Fire Area over Month")
plt.xlabel("Month")
plt.ylabel("Average Estimated Fire Area (km²)")
plt.xticks(range(1, 13))
plt.legend(title="Year", bbox_to_anchor=(1.05, 1), loc="upper left")
plt.grid(True)
plt.tight_layout()

plt.show()

# Verify new columns
print("\nYear and Month columns:")
print(df[["Date", "Year", "Month"]].head())
plt.show()

# TASK 1.3 - Mean Estimated Fire Brightness across Regions

# Create a bar plot
plt.figure(figsize=(10, 6))

# Seaborn bar plot
sns.barplot(data=df, x="Region", y="Mean_estimated_fire_brightness")

# Customize chart
plt.xlabel("Region")
plt.ylabel("Mean Estimated Fire Brightness (Kelvin)")
plt.title("Distribution of Mean Estimated Fire Brightness across Regions")

# Display chart
plt.show()

# Calculate total pixel count by region
region_counts = df.groupby("Region")["Count"].sum()

print("\nTotal Pixel Count by Region:")
print(region_counts)

# TASK 1.4 - Regional Distribution of Fire Pixels

plt.figure(figsize=(9, 9))

plt.pie(region_counts, labels=region_counts.index, autopct="%1.1f%%", startangle=90)

plt.title("Percentage Distribution of Fire Pixels across Regions")
plt.axis("equal")

plt.show()

# TASK 1.5 - Customize Pie Chart

plt.figure(figsize=(10, 8))

explode = (0, 0.1, 0, 0, 0, 0, 0)

plt.pie(
    region_counts,
    labels=region_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=explode,
    shadow=True,
    pctdistance=0.75,
)

plt.title("Customized Percentage Distribution of Fire Pixels across Regions")

plt.axis("equal")
plt.tight_layout()
plt.show()

# TASK 1.6 - Histogram of Mean Estimated Fire Brightness

plt.figure(figsize=(10, 6))

plt.hist(df["Mean_estimated_fire_brightness"], bins=20, edgecolor="black")

plt.xlabel("Mean Estimated Fire Brightness (Kelvin)")
plt.ylabel("Frequency")
plt.title("Distribution of Mean Estimated Fire Brightness")

plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

# TASK 1.7 - Distribution of Fire Brightness across Regions

plt.figure(figsize=(12, 6))

sns.histplot(data=df, x="Mean_estimated_fire_brightness", hue="Region", bins=20)

plt.title("Distribution of Mean Estimated Fire Brightness across Regions")
plt.xlabel("Mean Estimated Fire Brightness (Kelvin)")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()

# TASK 1.8 - Scatter Plot: Fire Radiative Power vs Confidence

plt.figure(figsize=(10, 6))

plt.scatter(df["Mean_estimated_fire_radiative_power"], df["Mean_confidence"], alpha=0.5)

plt.xlabel("Mean Estimated Fire Radiative Power (MW)")
plt.ylabel("Mean Confidence")
plt.title("Mean Estimated Fire Radiative Power vs Mean Confidence")

plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# Calculate Pearson correlation
correlation = df["Mean_estimated_fire_radiative_power"].corr(df["Mean_confidence"])

print("\nPearson Correlation:")
print(correlation)

# TASK 1.9 - Map of Australia's Seven Wildfire Regions

# Create base map of Australia
# Create Australia map using Esri tiles
australia_map = folium.Map(location=[-25.2744, 133.7751], zoom_start=4, tiles=None)

# Add Esri World Street Map tiles
folium.TileLayer(
    tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
    attr="Tiles © Esri",
    name="Esri World Street Map",
).add_to(australia_map)

# Representative locations for the seven regions
regions = {
    "NSW": [-33.8688, 151.2093],
    "NT": [-12.4634, 130.8456],
    "QL": [-27.4698, 153.0251],
    "SA": [-34.9285, 138.6007],
    "TA": [-42.8821, 147.3272],
    "VI": [-37.8136, 144.9631],
    "WA": [-31.9505, 115.8605],
}

# Add markers for each region
for region, coordinates in regions.items():

    folium.Marker(
        location=coordinates, popup=f"Wildfire Region: {region}", tooltip=region
    ).add_to(australia_map)

# Save map
map_path = "../outputs/maps/australia_wildfire_regions.html"

australia_map.save(map_path)

print("\nAustralia Wildfire Map created successfully!")
print(f"Map saved to: {map_path}")
