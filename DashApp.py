import pandas as pd
from dash import Dash, html, dcc, Input, Output
import plotly.express as px

SalesData = pd.read_csv("./Task2Output.csv")
SalesData = SalesData.sort_values(by="date")

app = Dash(__name__)

app.layout = html.Div(style={'backgroundColor': '#EAEAEA', 'padding': '20px', 'fontFamily': 'Arial'}, children=[
    html.H1("Soul Foods: Pink Morsel Sales", id="header", style={"textAlign": "center", "color": "#2C3E50"}),

    html.Div(style={'textAlign': 'center', 'marginBottom': '20px'}, children=[
        dcc.RadioItems(
            id='region-filter',
            options=[
                {'label': ' North ', 'value': 'north'},
                {'label': ' East ', 'value': 'east'},
                {'label': ' South ', 'value': 'south'},
                {'label': ' West ', 'value': 'west'},
                {'label': ' All Regions ', 'value': 'all'}
            ],
            value='all',
            inline=True,
            style={'fontSize': '18px', 'color': '#2C3E50'}
        )
    ]),

    dcc.Graph(id="sales-line-chart")
])

@app.callback(
    Output("sales-line-chart", "figure"),
    Input("region-filter", "value")
)
def update_graph(selected_region):
    if selected_region == "all":
        filtered_data = SalesData
    else:
        filtered_data = SalesData[SalesData["region"] == selected_region]

    Figure = px.line(
        filtered_data, 
        x="date", 
        y="sales", 
        title=f"Sales Over Time: {selected_region.capitalize()}",
        labels={"sales": "Total Sales ($)", "date": "Date"} 
    )

    Figure.update_layout(
        plot_bgcolor='#FFFFFF',
        paper_bgcolor='#EAEAEA',
        font_color='#2C3E50',
        title_x=0.5
    )

    return Figure

if __name__ == '__main__':
    app.run(debug=True)