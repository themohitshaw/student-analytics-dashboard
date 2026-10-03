# Libraries
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, dcc, html, page_container , callback , Input , Output
import dash_bootstrap_components as dbc

# Create Dash App

app = Dash(
    __name__,
    pages_folder="pages",
    use_pages=True,
    external_stylesheets=[
        dbc.themes.BOOTSTRAP
    ],
    title="Student Analytics Dashboard"
)

# App Layout

app.layout = html.Div(
    [
        # ==========================================
        # SPLASH SCREEN
        # ==========================================

        html.Div(
            [
                html.Div(
                    [
                        html.Div(
                            "🎓",
                            className="splash-logo"
                        ),

                        html.H1(
                            "Student Analytics",
                            className="splash-title"
                        ),

                        html.H3(
                            "DASHBOARD",
                            className="splash-subtitle"
                        ),
                        html.Div(
                            className="splash-loader"
                        ),

                        html.P(
                            "Loading...",
                            className="splash-loading-text"
                        )
                    ],
                    className="splash-content"
                )
            ],
            id="splash-screen",
            className="splash-screen"
        ),

        dcc.Location(
            id = "url"
        ),
        # ==========================================
        # MAIN DASHBOARD HEADER
        # ==========================================

        html.Div(
            [
                html.H1(
                    "Student Performance & Placement Analysis Dashboard",
                    className="fw-bold text-white text-center mb-2"
                )
            ],

            className="py-4 px-3",

            style={
                "background": "linear-gradient(135deg, #0f172a, #2563eb)",
                "boxShadow": "0 4px 15px rgba(0, 0, 0, 0.15)"
            }
        ),

        # ==========================================
        # NAVIGATION BAR
        # ==========================================

        html.Nav(
            [
                html.A(
                    "🏠 Home",
                    href="/",
                    className="nav-link active",
                    id = "nav_home"
                ),

                html.A(
                    "👨‍🎓 Students",
                    href="/students",
                    className="nav-link",
                    id = "nav_students"
                ),

                html.A(
                    "📊 Performance",
                    href="/performance",
                    className="nav-link",
                    id = "nav_performance"
                ),

                html.A(
                    "💼 Placement",
                    href="/placement",
                    className="nav-link",
                    id = "nav_placement"
                ),

                html.A(
                    "💰 Fees",
                    href="/fees",
                    className="nav-link",
                    id = "nav_fees"
                ),

                html.A(
                    "🎓 Scholarship",
                    href="/scholarship",
                    className="nav-link",
                    id = "nav_scholarship"
                )
            ],
            style={
                "position": "sticky",
                "top": "0",
                "zIndex": "1000",
                "backgroundColor": "white",
                "width": "100%",
                "boxShadow": "0 2px 8px rgba(0, 0, 0, 0.1)"
            },
            className=(
                "d-flex flex-wrap "
                "justify-content-center "
                "align-items-center "
                "gap-2 "
                "p-3 "
                "bg-white "
                "shadow-sm"
            )
        ),


        # ==========================================
        # PAGE CONTENT
        # ==========================================

        html.Main(
            dcc.Loading(
                page_container,
                type="circle"
            ),
            className="container-fluid px-3 px-md-4 py-4"
        )

    ],

    style={
        "backgroundColor": "#f1f5f9",
        "minHeight": "100vh"
    }
)

@callback(
    Output("nav_home" , "className"),
    Output("nav_students" , "className"),
    Output("nav_performance" , "className"),
    Output("nav_placement" , "className"),
    Output("nav_fees" , "className"),
    Output("nav_scholarship" , "className"),

    Input("url" , "pathname")
)

def update(pathname):
    return(
        "nav-link active" if pathname == "/" else "nav-link",
        "nav-link active" if pathname == "/students" else "nav-link",
        "nav-link active" if pathname == "/performance" else "nav-link",
        "nav-link active" if pathname == "/placement" else "nav-link",
        "nav-link active" if pathname == "/fees" else "nav-link",
        "nav-link active" if pathname == "/scholarship" else "nav-link"
    )

# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(
        debug=True,
        port=4325
    )