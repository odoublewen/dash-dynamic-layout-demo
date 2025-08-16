import dash
from dash import Input, Output, callback, dcc, html

dash.register_page(__name__, path_template=f"/analytics/<analytics_arg>")


def layout(**kwargs):
    if "analytics_arg" not in kwargs:
        return None
    return html.Div(
        [
            html.H1("This is our {analytics_arg} Analytics page".format(**kwargs)),
            html.Div(
                [
                    "Select a city: ",
                    dcc.RadioItems(
                        options=["New York City", "Montreal", "San Francisco"],
                        value="Montreal",
                        id="analytics-input",
                    ),
                ]
            ),
            html.Br(),
            html.Div(id="analytics-output"),
        ]
    )


@callback(Output("analytics-output", "children"), Input("analytics-input", "value"))
def update_city_selected(input_value):
    return f"You selected: {input_value}"
