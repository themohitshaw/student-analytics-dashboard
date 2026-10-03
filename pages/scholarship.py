import dataframe
import plotly.express as px
import pandas as pd
from dash import Dash, html, dcc, callback, Input, Output, register_page, dash_table


register_page(
    __name__,
    path="/scholarship",
    name="Scholarship",
    title="Dashboard Scholarship"
)


layout = html.Div(
    [
        # =========================
        # PAGE HEADER
        # =========================
        html.Div(
            [
                html.H2(
                    "Analyze scholarship distribution",
                    className="scholarship-page-title"
                )
            ],
            className="scholarship-header"
        ),

        # =========================
        # FILTERS
        # =========================
        html.Div(
            [
                dcc.Dropdown(
                    id="department_filter_scholarship",
                    options=[
                        {"label": col, "value": col}
                        for col in dataframe.df["Department"].unique()
                    ],
                    placeholder="Select Department",
                    className="scholarship-dropdown"
                ),

                dcc.Dropdown(
                    id="course_filter_scholarship",
                    options=[
                        {"label": col, "value": col}
                        for col in dataframe.df["Course"].unique()
                    ],
                    placeholder="Select Course",
                    className="scholarship-dropdown"
                ),

                dcc.Dropdown(
                    id="gender_filter_scholarship",
                    options=[
                        {"label": col, "value": col}
                        for col in dataframe.df["Gender"].unique()
                    ],
                    placeholder="Select Gender",
                    className="scholarship-dropdown"
                ),

                dcc.Dropdown(
                    id="admission_year_filter_scholarship",
                    options=[
                        {"label": col, "value": col}
                        for col in dataframe.df["Admission_Year"].unique()
                    ],
                    placeholder="Select Admission Year",
                    className="scholarship-dropdown"
                ),

                dcc.Dropdown(
                    id="scholarship_filter_scholarship",
                    options=[
                        {"label": col, "value": col}
                        for col in dataframe.df["Scholarship"].unique()
                    ],
                    placeholder="Select Scholarship",
                    className="scholarship-dropdown"
                )
            ],
            className="scholarship-filter-grid"
        ),

        # =========================
        # KPI CARDS
        # =========================
        html.Div(
            [
                html.Div(
                    [
                        html.P(
                            "Total Scholarship Students",
                            className="scholarship-kpi-title"
                        ),
                        html.P(
                            id="total_scholarship_students",
                            className="scholarship-kpi-value"
                        )
                    ],
                    className="scholarship-kpi-card"
                ),

                html.Div(
                    [
                        html.P(
                            "Scholarship Percentage",
                            className="scholarship-kpi-title"
                        ),
                        html.P(
                            id="scholarship_percentage",
                            className="scholarship-kpi-value"
                        )
                    ],
                    className="scholarship-kpi-card"
                ),

                html.Div(
                    [
                        html.P(
                            "Non-Scholarship Students",
                            className="scholarship-kpi-title"
                        ),
                        html.P(
                            id="non_scholarship_students",
                            className="scholarship-kpi-value"
                        )
                    ],
                    className="scholarship-kpi-card"
                )
            ],
            className="scholarship-kpi-grid"
        ),

        # =========================
        # GRAPHS
        # =========================
        html.Div(
            [
                html.Div(
                    [
                        dcc.Graph(
                            id="scholarship_distribution_graph"
                        )
                    ],
                    className="scholarship-chart-card"
                ),

                html.Div(
                    [
                        dcc.Graph(
                            id="scholarship_by_department_graph"
                        )
                    ],
                    className="scholarship-chart-card"
                ),

                html.Div(
                    [
                        dcc.Graph(
                            id="scholarship_by_gender_graph"
                        )
                    ],
                    className="scholarship-chart-card"
                ),

                html.Div(
                    [
                        dcc.Graph(
                            id="scholarship_by_admission_year_graph"
                        )
                    ],
                    className="scholarship-chart-card"
                ),

                html.Div(
                    [
                        dcc.Graph(
                            id="scholarship_by_total_score_graph"
                        )
                    ],
                    className="scholarship-chart-card scholarship-chart-full"
                )
            ],
            className="scholarship-chart-grid"
        ),

        # =========================
        # TABLE
        # =========================
        html.Div(
            [
                html.H3(
                    "Scholarship Student Details",
                    className="scholarship-table-title"
                ),

                dash_table.DataTable(
                    id="main_scholarship_table",
                    data=dataframe.df.to_dict("records"),
                    columns=[
                        {"name": "Student_ID", "id": "Student_ID"},
                        {"name": "Student_Name", "id": "Student_Name"},
                        {"name": "Gender", "id": "Gender"},
                        {"name": "Department", "id": "Department"},
                        {"name": "Course", "id": "Course"},
                        {"name": "Admission_Year", "id": "Admission_Year"},
                        {"name": "Total_Score", "id": "Total_Score"},
                        {"name": "Grade", "id": "Grade"},
                        {"name": "Scholarship", "id": "Scholarship"},
                    ],
                    sort_action="native",
                    filter_action="native",
                    page_size=10,

                    style_table={
                        "overflowX": "auto",
                        "borderRadius": "12px",
                        "overflow": "hidden"
                    },

                    style_header={
                        "backgroundColor": "#0f172a",
                        "color": "white",
                        "fontWeight": "bold",
                        "textAlign": "center",
                        "padding": "12px"
                    },

                    style_cell={
                        "textAlign": "center",
                        "padding": "10px",
                        "fontFamily": "Arial, sans-serif",
                        "fontSize": "14px",
                        "minWidth": "120px"
                    },

                    style_data={
                        "backgroundColor": "white",
                        "borderBottom": "1px solid #e5e7eb"
                    },

                    style_data_conditional=[
                        {
                            "if": {"row_index": "odd"},
                            "backgroundColor": "#f8fafc"
                        },
                        {
                            "if": {
                                "filter_query": '{Scholarship} = "Yes"'
                            },
                            "backgroundColor": "#ecfdf5"
                        }
                    ]
                )
            ],
            className="scholarship-table-card"
        )
    ],
    className="scholarship-container"
)


# =========================================================
# CALLBACK
# =========================================================

@callback(
    Output("total_scholarship_students", "children"),
    Output("scholarship_percentage", "children"),
    Output("non_scholarship_students", "children"),
    Output("scholarship_distribution_graph", "figure"),
    Output("scholarship_by_department_graph", "figure"),
    Output("scholarship_by_gender_graph", "figure"),
    Output("scholarship_by_admission_year_graph", "figure"),
    Output("scholarship_by_total_score_graph", "figure"),
    Output("main_scholarship_table", "data"),

    Input("department_filter_scholarship", "value"),
    Input("course_filter_scholarship", "value"),
    Input("gender_filter_scholarship", "value"),
    Input("admission_year_filter_scholarship", "value"),
    Input("scholarship_filter_scholarship", "value")
)
def update(
    department_filter_scholarship,
    course_filter_scholarship,
    gender_filter_scholarship,
    admission_year_filter_scholarship,
    scholarship_filter_scholarship):


    filtered_df = dataframe.df.copy()

    if department_filter_scholarship:
        filtered_df = filtered_df[
            filtered_df["Department"] == department_filter_scholarship
        ]

    if course_filter_scholarship:
        filtered_df = filtered_df[
            filtered_df["Course"] == course_filter_scholarship
        ]

    if gender_filter_scholarship:
        filtered_df = filtered_df[
            filtered_df["Gender"] == gender_filter_scholarship
        ]

    if admission_year_filter_scholarship:
        filtered_df = filtered_df[
            filtered_df["Admission_Year"] == admission_year_filter_scholarship
        ]

    if scholarship_filter_scholarship:
        filtered_df = filtered_df[
            filtered_df["Scholarship"] == scholarship_filter_scholarship
        ]

    # =========================
    # KPI
    # =========================

    kpi_card_1 = f"{len(filtered_df[filtered_df['Scholarship'] == 'Yes'])}"

    if len(filtered_df) > 0:
        kpi_card_2 = (
            f"{(len(filtered_df[filtered_df['Scholarship'] == 'Yes']))/
            (len(filtered_df['Student_ID'])) * 100:.2f}%"
        )
    else:
        kpi_card_2 = "0.00%"

    kpi_card_3 = f"{len(filtered_df[filtered_df['Scholarship'] == 'No'])}"

    # =========================
    # SCHOLARSHIP DISTRIBUTION
    # =========================

    groupby_by_scholarship = (
        filtered_df
        .groupby(["Scholarship"])["Student_ID"]
        .count()
        .reset_index()
    )

    fig_by_scholarship = px.pie(
        groupby_by_scholarship,
        names="Scholarship",
        values="Student_ID",
        hole=0.6,
        title="Scholarship Distribution"
    )

    # =========================
    # SCHOLARSHIP BY DEPARTMENT
    # =========================

    groupby_scholarship_department = (
        filtered_df
        .groupby(
            ["Department", "Scholarship"],
            as_index=False
        )["Student_ID"]
        .count()
    )

    fig_scholarship_department = px.bar(
        groupby_scholarship_department,
        x="Department",
        y="Student_ID",
        barmode="group",
        color="Scholarship",
        title="Scholarship by Department",
        labels={
            "Student_ID": "No of Students"
        },
        text="Student_ID"
    )

    fig_scholarship_department.update_traces(
        textposition="outside"
    )

    # =========================
    # SCHOLARSHIP BY GENDER
    # =========================

    groupby_scholarship_gender = (
        filtered_df
        .groupby(
            ["Gender", "Scholarship"],
            as_index=False
        )["Student_ID"]
        .count()
    )

    fig_scholarship_gender = px.bar(
        groupby_scholarship_gender,
        x="Gender",
        y="Student_ID",
        barmode="group",
        color="Scholarship",
        text="Student_ID",
        labels={
            "Student_ID": "No of Students"
        },
        title="Scholarship by Gender"
    )

    fig_scholarship_gender.update_traces(
        textposition="outside"
    )

    # =========================
    # SCHOLARSHIP BY ADMISSION YEAR
    # =========================

    groupby_scholarship_admission_year = (
        filtered_df
        .groupby(
            ["Admission_Year", "Scholarship"],
            as_index=False
        )["Student_ID"]
        .count()
    )

    fig_scholarship_admission_year = px.bar(
        groupby_scholarship_admission_year,
        x="Admission_Year",
        y="Student_ID",
        barmode="group",
        color="Scholarship",
        text="Student_ID",
        labels={
            "Student_ID": "No of Students",
            "Admission_Year": "Admission Year"
        },
        title="Scholarship by Admission Year"
    )

    fig_scholarship_admission_year.update_traces(
        textposition="outside"
    )

    # =========================
    # SCHOLARSHIP BY TOTAL SCORE
    # =========================

    fig_scholarship_total_score = px.box(
        filtered_df,
        x="Scholarship",
        y="Total_Score",
        labels={
            "Total_Score": "Total Score"
        },
        color="Scholarship"
    )

    # =========================
    # TABLE DATA
    # =========================

    data = filtered_df.to_dict("records")

    return (
        kpi_card_1,
        kpi_card_2,
        kpi_card_3,
        fig_by_scholarship,
        fig_scholarship_department,
        fig_scholarship_gender,
        fig_scholarship_admission_year,
        fig_scholarship_total_score,
        data
    )