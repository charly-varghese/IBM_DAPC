# ==========================================
# IBM DAPC – Course 08
# Module 04 – Lab 02
# Dash Basics: HTML and Core Components
# ==========================================

# Import required packages
# Import required packages

import pandas as pd
import plotly.express as px
import dash

from dash import dcc
from dash import html
from pathlib import Path

print("All required libraries imported successfully!")


# Read airline dataset

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "airline_data.csv"

print("Dataset Path:", DATA_PATH)
print("File Exists:", DATA_PATH.exists())

airline_data = pd.read_csv(
    DATA_PATH,
    encoding="ISO-8859-1",
    dtype={
        "Div1Airport": str,
        "Div1TailNum": str,
        "Div2Airport": str,
        "Div2TailNum": str,
    },
)

print("\nDataset loaded successfully!")
print("Dataset Shape:", airline_data.shape)
print("First 5 Rows:")
print(airline_data.head())


# Randomly sample 500 data points

data = airline_data.sample(n=500, random_state=42)

print("Sample created successfully!")
print("Sample Shape:", data.shape)
print("\nFirst 5 sampled rows:")
print(data.head())

# Create Pie Chart

fig = px.pie(
    data,
    values="Flights",
    names="DistanceGroup",
    title="Distance group proportion by flights",
)

# fig.show()
# fig.show(renderer="browser")


# Save Pie Chart as an interactive HTML file

# fig.write_html("airline_pie_chart.html", auto_open=True)

# print("Pie chart saved successfully!")


# Create a Dash application

app = dash.Dash(__name__)

# Create the application layout

app.layout = html.Div(
    children=[
        html.H1(
            html.H1(
                "Airline On-time Performance Dashboard",
                style={"textAlign": "center", "color": "#503D36", "font-size": 50},
            ),
        ),
        html.P(
            "Proportion of distance group (250 mile distance interval group) by flights.",
            style={"textAlign": "center", "color": "#F57241"},
        ),
        dcc.Graph(figure=fig),
    ]
)
# Run the application

if __name__ == "__main__":
    app.run()
