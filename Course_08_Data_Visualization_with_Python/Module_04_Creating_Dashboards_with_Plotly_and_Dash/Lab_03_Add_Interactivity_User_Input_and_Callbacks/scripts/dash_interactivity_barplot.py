# ==========================================
# IBM DAPC – Course 08
# Module 04 – Lab 03
# Task 4 – Practice Exercise
# Airline Destination State Bar Chart
# ==========================================

# Import required libraries

import pandas as pd
import plotly.express as px
import dash

from dash import dcc
from dash import html
from dash.dependencies import Input, Output

from pathlib import Path

print("All required libraries imported successfully!")

# Read the airline dataset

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

print("\nFirst 5 Rows:")
print(airline_data.head())

# Create a Dash application

app = dash.Dash(__name__)


# Create the application layout

app.layout = html.Div(
    children=[
        html.H1(
            "Airline Performance Dashboard",
            style={"textAlign": "center", "color": "#503D36", "font-size": 40},
        ),
        html.Div(
            [
                "Input Year: ",
                dcc.Input(
                    id="input-year",
                    value="2010",
                    type="number",
                    style={"height": "50px", "font-size": 35},
                ),
            ],
            style={"font-size": 40},
        ),
        html.Br(),
        html.Br(),
        html.Div(dcc.Graph(id="bar-plot")),
    ]
)
# Add callback decorator


@app.callback(
    Output(component_id="bar-plot", component_property="figure"),
    Input(component_id="input-year", component_property="value"),
)
def get_graph(entered_year):

    # Filter data based on selected year
    df = airline_data[airline_data["Year"] == int(entered_year)]

    # Group by destination state and calculate total flights
    bar_data = df.groupby("DestState")["Flights"].sum().reset_index()

    # Create the bar chart
    fig = px.bar(
        bar_data,
        x="DestState",
        y="Flights",
        title="Total number of flights to the destination state split by reporting airline",
    )

    # Update chart layout
    fig.update_layout(
        title="Flights to Destination State",
        xaxis_title="DestState",
        yaxis_title="Flights",
    )

    return fig


# Run the application

if __name__ == "__main__":
    app.run()
