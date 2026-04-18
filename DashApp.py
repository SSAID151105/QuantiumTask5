import pandas as pd
from dash import Dash, html, dcc
import plotly.express as px

SalesData = pd.read_csv("./Task2Output.csv")
SalesData = SalesData.sort_values(by="date")
app = Dash(__name__)

Figure = px.line(
    SalesData, 
    x="date", 
    y="sales", 
    title="Pink Morsel Sales Over Time",
    labels={"sales": "Total Sales ($)", "date": "Date"} 
)

app.layout = html.Div(children=[
    html.H1("Soul Foods: Pink Morsel Sales", style={"textAlign": "center"}),

    dcc.Graph(
        id="sales-line-chart", 
        figure=Figure
    )
])

if __name__ == '__main__':
    app.run(debug=True)