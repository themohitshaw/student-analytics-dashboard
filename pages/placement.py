import dataframe
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, callback, Input, Output, register_page, dash_table


register_page(
    __name__,
    path="/placement",
    name="Placement",
    title="Dashboard Placement"
)


layout = html.Div(
    [

        # =========================================
        # PAGE HEADER
        # =========================================

        html.Div(
            [
                html.H1(
                    "Placement Analysis",
                    className="placement-title"
                ),

                html.P(
                    "Analyze student placement performance and package trends.",
                    className="placement-subtitle"
                )
            ],
            className="placement-header"
        ),


        # =========================================
        # FILTER CARD
        # =========================================

        html.Div(
            [
                html.H3(
                    "Filters",
                    className="section-title"
                ),

                html.Div(
                    [
                        dcc.Dropdown(
                            id="department_filter_dropdown",
                            options=[
                                {
                                    "label": col,
                                    "value": col
                                }
                                for col in dataframe.df[
                                    "Department"
                                ].unique()
                            ],
                            placeholder="Select Department",
                            className="placement-dropdown"
                        ),

                        dcc.Dropdown(
                            id="course_filter_dropdown",
                            options=[
                                {
                                    "label": col,
                                    "value": col
                                }
                                for col in dataframe.df[
                                    "Course"
                                ].unique()
                            ],
                            placeholder="Select Course",
                            className="placement-dropdown"
                        ),

                        dcc.Dropdown(
                            id="gender_filter_dropdown",
                            options=[
                                {
                                    "label": col,
                                    "value": col
                                }
                                for col in dataframe.df[
                                    "Gender"
                                ].unique()
                            ],
                            placeholder="Select Gender",
                            className="placement-dropdown"
                        ),

                        dcc.Dropdown(
                            id="admission_year_filter_dropdown",
                            options=[
                                {
                                    "label": col,
                                    "value": col
                                }
                                for col in dataframe.df[
                                    "Admission_Year"
                                ].unique()
                            ],
                            placeholder="Select Admission Year",
                            className="placement-dropdown"
                        ),

                        dcc.Dropdown(
                            id="placement_status_filter_dropdown",
                            options=[
                                {
                                    "label": col,
                                    "value": col
                                }
                                for col in dataframe.df[
                                    "Placement_Status"
                                ].unique()
                            ],
                            placeholder="Select Placement Status",
                            className="placement-dropdown"
                        ),

                        dcc.Dropdown(
                            id="scholarship_year_filter_dropdown",
                            options=[
                                {
                                    "label": col,
                                    "value": col
                                }
                                for col in dataframe.df[
                                    "Scholarship"
                                ].unique()
                            ],
                            placeholder="Select Scholarship",
                            className="placement-dropdown"
                        )
                    ],

                    className="placement-filter-grid"
                )
            ],

            className="placement-filter-card"
        ),


        # =========================================
        # KPI CARDS
        # =========================================

        html.Div(
            [

                html.Div(
                    [
                        html.P(
                            "Total Students",
                            className="placement-kpi-title"
                        ),

                        html.P(
                            id = "total_student" ,
                            className="placement-kpi-value"
                        )
                    ],

                    className="placement-kpi-card"
                ),


                html.Div(
                    [
                        html.P(
                            "Placed Students",
                            className="placement-kpi-title"
                        ),

                        html.P(
                            id = "placed_students",
                            className="placement-kpi-value"
                        )
                    ],

                    className="placement-kpi-card"
                ),


                html.Div(
                    [
                        html.P(
                            "Not Placed Students",
                            className="placement-kpi-title"
                        ),

                        html.P(
                            id = "not_placed_students",
                            className="placement-kpi-value"
                        )
                    ],

                    className="placement-kpi-card"
                ),


                html.Div(
                    [
                        html.P(
                            "Placement Rate",
                            className="placement-kpi-title"
                        ),

                        html.P(
                            id = "placed_rate",
                            className="placement-kpi-value"
                        )
                    ],

                    className="placement-kpi-card"
                ),


                html.Div(
                    [
                        html.P(
                            "Average Package",
                            className="placement-kpi-title"
                        ),

                        html.P(
                            id = "average_package",
                            className="placement-kpi-value"
                        )
                    ],

                    className="placement-kpi-card"
                ),


                html.Div(
                    [
                        html.P(
                            "Highest Package",
                            className="placement-kpi-title"
                        ),

                        html.P(
                            id = "highest_package",
                            className="placement-kpi-value"
                        )
                    ],

                    className="placement-kpi-card"
                )

            ],

            className="placement-kpi-grid"
        ),


        # =========================================
        # GRAPHS
        # =========================================

        html.Div(
            [

                html.Div(
                    [
                        dcc.Graph(
                            id="placement_status_graph"
                        )
                    ],

                    className="placement-graph-card"
                ),


                html.Div(
                    [
                        dcc.Graph(
                            id="department_graph"
                        )
                    ],

                    className="placement-graph-card"
                ),


                html.Div(
                    [
                        dcc.Graph(
                            id="department_average_package_graph"
                        )
                    ],

                    className="placement-graph-card"
                ),


                html.Div(
                    [
                        dcc.Graph(
                            id="placement_package_lpa_graph"
                        )
                    ],

                    className="placement-graph-card"
                ),


                html.Div(
                    [
                        dcc.Graph(
                            id="total_score_placement_package_lpa_graph"
                        )
                    ],

                    className="placement-graph-card placement-graph-wide"
                )

            ],

            className="placement-graphs-grid"
        ),


        # =========================================
        # TABLE
        # =========================================

        html.Div(
            [
                html.H3(
                    "📋 Placement Student Details",
                    className="section-title"
                ),

                dash_table.DataTable(
                    id="placement_main_table",

                    data=dataframe.df.to_dict("records"),

                    columns=[
                        {
                            "name": "Student ID",
                            "id": "Student_ID"
                        },
                        {
                            "name": "Student Name",
                            "id": "Student_Name"
                        },
                        {
                            "name": "Department",
                            "id": "Department"
                        },
                        {
                            "name": "Course",
                            "id": "Course"
                        },
                        {
                            "name": "Total Score",
                            "id": "Total_Score"
                        },
                        {
                            "name": "Grade",
                            "id": "Grade"
                        },
                        {
                            "name": "Placement Status",
                            "id": "Placement_Status"
                        },
                        {
                            "name": "Placement Package (LPA)",
                            "id": "Placement_Package_LPA"
                        }
                    ],

                    page_size=10,

                    sort_action="native",

                    filter_action="native",

                    style_table={
                        "overflowX": "auto",
                        "borderRadius": "12px",
                        "overflow": "hidden"
                    },

                    style_header={
                        "backgroundColor": "#0f172a",
                        "color": "white",
                        "fontWeight": "700",
                        "textAlign": "center",
                        "padding": "14px"
                    },

                    style_cell={
                        "textAlign": "center",
                        "padding": "12px",
                        "fontSize": "14px",
                        "border": "1px solid #e5e7eb"
                    },

                    style_data_conditional=[
                        {
                            "if": {
                                "row_index": "odd"
                            },
                            "backgroundColor": "#f8fafc"
                        },
                        {
                            "if": {
                                "state": "active"
                            },
                            "backgroundColor": "#eff6ff",
                            "border": "1px solid #2563eb"
                        }
                    ]
                )

            ],

            className="performance-table-card"
        )

    ],

    className="placement-container"
)


# =========================================================
# CALLBACK
# =========================================================

@callback(
    Output(
        "total_student",
        "children"
    ),
    Output(
        "placed_students",
        "children"
    ),
    Output(
        "not_placed_students",
        "children"
    ),
    Output(
        "placed_rate",
        "children"
    ),
    Output(
        "average_package",
        "children"
    ),
    Output(
        "highest_package",
        "children"
    ),
    
    Output(
        "placement_status_graph",
        "figure"
    ),

    Output(
        "department_graph",
        "figure"
    ),

    Output(
        "department_average_package_graph",
        "figure"
    ),

    Output(
        "placement_package_lpa_graph",
        "figure"
    ),

    Output(
        "total_score_placement_package_lpa_graph",
        "figure"
    ),

    Output(
        "placement_main_table",
        "data"
    ),

    Input(
        "department_filter_dropdown",
        "value"
    ),

    Input(
        "course_filter_dropdown",
        "value"
    ),

    Input(
        "gender_filter_dropdown",
        "value"
    ),

    Input(
        "admission_year_filter_dropdown",
        "value"
    ),

    Input(
        "placement_status_filter_dropdown",
        "value"
    ),

    Input(
        "scholarship_year_filter_dropdown",
        "value"
    )
)


def update(
    department_filter_dropdown,
    course_filter_dropdown,
    gender_filter_dropdown,
    admission_year_filter_dropdown,
    placement_status_filter_dropdown,
    scholarship_year_filter_dropdown
):

    filtered_df = dataframe.df.copy()

    if department_filter_dropdown:
        filtered_df = filtered_df[
            filtered_df["Department"]
            == department_filter_dropdown
        ]

    if course_filter_dropdown:
        filtered_df = filtered_df[
            filtered_df["Course"]
            == course_filter_dropdown
        ]

    if gender_filter_dropdown:
        filtered_df = filtered_df[
            filtered_df["Gender"]
            == gender_filter_dropdown
        ]

    if admission_year_filter_dropdown:
        filtered_df = filtered_df[
            filtered_df["Admission_Year"]
            == admission_year_filter_dropdown
        ]

    if placement_status_filter_dropdown:
        filtered_df = filtered_df[
            filtered_df["Placement_Status"]
            == placement_status_filter_dropdown
        ]

    if scholarship_year_filter_dropdown:
        filtered_df = filtered_df[
            filtered_df["Scholarship"]
            == scholarship_year_filter_dropdown
        ]

    kpi_card_1  = f"{len(filtered_df["Student_ID"])}"
    kpi_card_2 = f"{len(filtered_df[filtered_df["Placement_Status"]=="Placed"])}"
    kpi_card_3 = f"{len(filtered_df[filtered_df["Placement_Status"]=="Not Placed"])}"
    kpi_card_4 = f"{((len(filtered_df[filtered_df["Placement_Status"] == "Placed"]))/(len(filtered_df["Student_ID"])))*100:.2f}"
    kpi_card_5 = f"{filtered_df["Placement_Package_LPA"].mean():.2f} LPA"
    kpi_card_6 = f"{filtered_df['Placement_Package_LPA'].max():.2f} LPA"

    another_dataframe_for_placement = filtered_df[
        filtered_df["Placement_Status"].isin(
            ["Placed", "Not Placed"]
        )
    ][
        ["Student_ID", "Placement_Status"]
    ]


    groupby_placement = (
        another_dataframe_for_placement
        .groupby(["Placement_Status"])["Student_ID"]
        .count()
        .reset_index()
    )


    fig_placement = px.pie(
        groupby_placement,

        names="Placement_Status",

        values="Student_ID",

        title="Placement Vs Total number of students"
    )


    another_dataframe_for_department = filtered_df[
        filtered_df["Placement_Status"].isin(
            ["Placed"]
        )
    ][
        ["Department", "Placement_Status"]
    ]


    groupby_department = (
        another_dataframe_for_department
        .groupby(["Department"])["Placement_Status"]
        .count()
        .reset_index()
    )


    fig_department = px.bar(
        groupby_department,

        x="Department",

        y="Placement_Status",

        text="Placement_Status",

        color="Department",

        labels={
            "Placement_Status": "Placed"
        },

        title="Department Vs Placed"
    )


    fig_department.update_traces(
        textposition="outside"
    )


    groupby_department_average_package = (
        filtered_df
        .groupby(["Department"])["Placement_Package_LPA"]
        .mean()
        .reset_index()
    )


    fig_department_average_package = px.bar(
        groupby_department_average_package,

        x="Department",

        y="Placement_Package_LPA",

        text="Placement_Package_LPA",

        labels={
            "Placement_Package_LPA":
                "Average package(LPA)"
        },

        color="Department",

        title="Department vs Average Package in LPA"
    )


    fig_department_average_package.update_traces(
        textposition="outside",

        texttemplate="%{text:.2f}"
    )


    fig_Placement_Package_LPA_package_graph = px.histogram(
        filtered_df,

        x="Placement_Package_LPA"
    )


    fig_total_score_vs_package = px.scatter(
        filtered_df,

        x="Total_Score",

        y="Placement_Package_LPA",

        labels={
            "Placement_Package_LPA":
                "Package",

            "Total_Score":
                "Total Score"
        }
    )


    data = filtered_df.to_dict(
        "records"
    )


    return (
        kpi_card_1,
        kpi_card_2,
        kpi_card_3,
        kpi_card_4,
        kpi_card_5,
        kpi_card_6,

        fig_placement,

        fig_department,

        fig_department_average_package,

        fig_Placement_Package_LPA_package_graph,

        fig_total_score_vs_package,

        data
    )




