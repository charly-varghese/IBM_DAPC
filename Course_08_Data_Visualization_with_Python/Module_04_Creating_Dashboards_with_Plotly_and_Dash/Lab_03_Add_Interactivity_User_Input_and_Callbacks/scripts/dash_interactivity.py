# ==========================================
# IBM DAPC – Course 08
# Module 04 – Lab 03
# Add Interactivity: User Input and Callbacks
# ==========================================

# Import required libraries

import pandas as pd
import plotly.graph_objects as go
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
# Create the Dash application layout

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
        html.Div(dcc.Graph(id="line-plot")),
    ]
)


# Add callback decorator
@app.callback(
    Output(component_id="line-plot", component_property="figure"),
    Input(component_id="input-year", component_property="value"),
)
def get_graph(entered_year):

    # Select data based on the entered year
    df = airline_data[airline_data["Year"] == int(entered_year)]

    # Group data by Month and calculate average arrival delay
    line_data = df.groupby("Month")["ArrDelay"].mean().reset_index()

    # Create the line chart
    fig = go.Figure(
        data=go.Scatter(
            x=line_data["Month"],
            y=line_data["ArrDelay"],
            mode="lines",
            marker=dict(color="green"),
        )
    )

    # Update chart layout
    fig.update_layout(
        title="Month vs Average Flight Delay Time",
        xaxis_title="Month",
        yaxis_title="ArrDelay",
    )

    return fig


# Run the application

if __name__ == "__main__":
    app.run()
