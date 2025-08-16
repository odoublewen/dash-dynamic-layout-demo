import dash
from dash import Dash, dcc, html
from flask import Flask

server = Flask(__name__)
app = Dash(__name__, use_pages=True, server=server)


app.layout = html.Div(
    [
        html.H1("Multi-page app with Dash Pages"),
        html.Div(
            [
                html.Div(dcc.Link("Home", href="/")),
                html.Div(dcc.Link("Foo Analytics", href="/analytics/foo")),
                html.Div(dcc.Link("Bar Analytics", href="/analytics/bar")),
            ]
        ),
        dash.page_container,
    ]
)

if __name__ == "__main__":
    app.run(debug=True)
