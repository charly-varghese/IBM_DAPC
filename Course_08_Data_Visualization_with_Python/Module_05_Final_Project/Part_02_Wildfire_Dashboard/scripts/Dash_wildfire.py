import pandas as pd
import dash
from dash import html, dcc
from dash.dependencies import Input, Output, State
import plotly.graph_objects as go
import plotly.express as px
from dash import no_update
import datetime as dt
from pathlib import Path

# Create Dash application
app = dash.Dash(__name__)

# Suppress callback exceptions
app.config.suppress_callback_exceptions = True

# Read local wildfire dataset
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = BASE_DIR / "data" / "Historical_Wildfires.csv"

df = pd.read_csv(DATA_PATH)

# Extract Month and Year from Date
df["Month"] = pd.to_datetime(df["Date"]).dt.month_name()
df["Year"] = pd.to_datetime(df["Date"]).dt.year

# Dashboard Layout
app.layout = html.Div(
    children=[
        html.H1(
            "Australia Wildfire Dashboard",
            style={"textAlign": "center", "color": "#503D36", "font-size": 26},
        ),
        # TASK 2.2 - Region Selection
        html.Div(
            [
                html.H2("Select Region:", style={"margin-right": "2em"}),
                dcc.RadioItems(
                    [
                        {"label": "New South Wales", "value": "NSW"},
                        {"label": "Northern Territory", "value": "NT"},
                        {"label": "Queensland", "value": "QL"},
                        {"label": "South Australia", "value": "SA"},
                        {"label": "Tasmania", "value": "TA"},
                        {"label": "Victoria", "value": "VI"},
                        {"label": "Western Australia", "value": "WA"},
                    ],
                    value="NSW",
                    id="region",
                    inline=True,
                ),
            ]
        ),
        # Year Dropdown
        html.Div(
            [
                html.H2("Select Year:", style={"margin-right": "2em"}),
                dcc.Dropdown(df.Year.unique(), value=2005, id="year"),
            ]
        ),
        # TASK 2.3 - Output Divisions for Two Graphs
        html.Div(
            [html.Div([], id="plot1"), html.Div([], id="plot2")],
            style={"display": "flex"},
        ),
        # Close app.layout
    ]
)


# TASK 2.4 - Callback Decorator


@app.callback(
    [
        Output(component_id="plot1", component_property="children"),
        Output(component_id="plot2", component_property="children"),
    ],
    [
        Input(component_id="region", component_property="value"),
        Input(component_id="year", component_property="value"),
    ],
)

# TASK 2.5 - Callback Function


def reg_year_display(input_region, input_year):

    # Filter data based on selected Region and Year
    region_data = df[df["Region"] == input_region]
    y_r_data = region_data[region_data["Year"] == input_year]

    # Plot 1 - Monthly Average Estimated Fire Area
    est_data = y_r_data.groupby("Month")["Estimated_fire_area"].mean().reset_index()

    fig1 = px.pie(
        est_data,
        values="Estimated_fire_area",
        names="Month",
        title="{} : Monthly Average Estimated Fire Area in year {}".format(
            input_region, input_year
        ),
    )

    # Plot 2 - Monthly Average Count of Pixels
    veg_data = y_r_data.groupby("Month")["Count"].mean().reset_index()

    fig2 = px.bar(
        veg_data,
        x="Month",
        y="Count",
        title="{} : Average Count of Pixels for Presumed Vegetation Fires in year {}".format(
            input_region, input_year
        ),
    )
    return [dcc.Graph(figure=fig1), dcc.Graph(figure=fig2)]


# Run Dashboard Application
if __name__ == "__main__":
    app.run(debug=True)
