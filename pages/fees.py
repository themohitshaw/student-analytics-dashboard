import dataframe
import pandas as pd
import plotly.express as px

from dash import (
    dcc,
    html,
    callback,
    Input,
    Output,
    register_page,
    dash_table
)

import dash_bootstrap_components as dbc


# ============================================================
# PAGE REGISTRATION
# ============================================================

register_page(
    __name__,
    path="/fees",
    name="Fees",
    title="Dashboard Fees"
)


# ============================================================
# PAGE LAYOUT
# ============================================================

layout = html.Div(
    [

        # ====================================================
        # PAGE HEADER
        # ====================================================

        html.Div(
            [
                html.H2(
                    "💰 Fees Analysis",
                    className="fw-bold text-white mb-2"
                ),

                html.P(
                    "Analyze student fee payment status, department-wise payment, and admission-year trends.",
                    className="text-white-50 mb-0"
                )
            ],
            className="fees-header"
        ),


        # ====================================================
        # FILTER SECTION
        # ====================================================

        html.Div(
            [
                html.Div(
                    [
                        html.H5(
                            "🔎 Filter Students",
                            className="fw-bold mb-3"
                        ),

                        dbc.Row(
                            [

                                dbc.Col(
                                    [
                                        html.Label(
                                            "Department",
                                            className="fw-semibold mb-1"
                                        ),

                                        dcc.Dropdown(
                                            id="dropdown_filter_department",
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
                                            clearable=True
                                        )
                                    ],
                                    xs=12,
                                    sm=6,
                                    lg=4,
                                    className="mb-3"
                                ),


                                dbc.Col(
                                    [
                                        html.Label(
                                            "Course",
                                            className="fw-semibold mb-1"
                                        ),

                                        dcc.Dropdown(
                                            id="dropdown_filter_course",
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
                                            clearable=True
                                        )
                                    ],
                                    xs=12,
                                    sm=6,
                                    lg=4,
                                    className="mb-3"
                                ),


                                dbc.Col(
                                    [
                                        html.Label(
                                            "Admission Year",
                                            className="fw-semibold mb-1"
                                        ),

                                        dcc.Dropdown(
                                            id="dropdown_filter_admission_year",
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
                                            clearable=True
                                        )
                                    ],
                                    xs=12,
                                    sm=6,
                                    lg=4,
                                    className="mb-3"
                                ),


                                dbc.Col(
                                    [
                                        html.Label(
                                            "Gender",
                                            className="fw-semibold mb-1"
                                        ),

                                        dcc.Dropdown(
                                            id="dropdown_filter_gender",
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
                                            clearable=True
                                        )
                                    ],
                                    xs=12,
                                    sm=6,
                                    lg=4,
                                    className="mb-3"
                                ),


                                dbc.Col(
                                    [
                                        html.Label(
                                            "Fee Status",
                                            className="fw-semibold mb-1"
                                        ),

                                        dcc.Dropdown(
                                            id="dropdown_filter_fee_status",
                                            options=[
                                                {
                                                    "label": col,
                                                    "value": col
                                                }
                                                for col in dataframe.df[
                                                    "Fee_Status"
                                                ].unique()
                                            ],
                                            placeholder="Select Fee Status",
                                            clearable=True
                                        )
                                    ],
                                    xs=12,
                                    sm=6,
                                    lg=4,
                                    className="mb-3"
                                )

                            ],
                            className="g-3"
                        )
                    ],

                    className="filter-card"
                )
            ],

            className="mb-4"
        ),


        # ====================================================
        # KPI CARDS
        # ====================================================

        html.Div(
            [

                # KPI 1
                html.Div(
                    [
                        html.Div(
                            "📊",
                            className="kpi-icon"
                        ),

                        html.P(
                            "Average Fees Paid",
                            className="kpi-title"
                        ),

                        html.H3(
                            id="average_fees_paid",
                            className="kpi-value"
                        ),

                        html.P(
                            "Average payment percentage",
                            className="kpi-subtitle"
                        )
                    ],
                    className="fees-kpi-card"
                ),


                # KPI 2
                html.Div(
                    [
                        html.Div(
                            "✅",
                            className="kpi-icon"
                        ),

                        html.P(
                            "Fully Paid Students",
                            className="kpi-title"
                        ),

                        html.H3(
                            id="fully_paid_students",
                            className="kpi-value"
                        ),

                        html.P(
                            "Students with 100% payment",
                            className="kpi-subtitle"
                        )
                    ],
                    className="fees-kpi-card"
                ),


                # KPI 3
                html.Div(
                    [
                        html.Div(
                            "💳",
                            className="kpi-icon"
                        ),

                        html.P(
                            "Partially Paid Students",
                            className="kpi-title"
                        ),

                        html.H3(
                            id="partially_paid_students",
                            className="kpi-value"
                        ),

                        html.P(
                            "50% to below 100%",
                            className="kpi-subtitle"
                        )
                    ],
                    className="fees-kpi-card"
                ),


                # KPI 4
                html.Div(
                    [
                        html.Div(
                            "⚠️",
                            className="kpi-icon"
                        ),

                        html.P(
                            "Students Below 50%",
                            className="kpi-title"
                        ),

                        html.H3(
                            id="students_below_50",
                            className="kpi-value"
                        ),

                        html.P(
                            "Students below 50% payment",
                            className="kpi-subtitle"
                        )
                    ],
                    className="fees-kpi-card"
                )

            ],

            className="fees-kpi-grid"
        ),


        # ====================================================
        # CHARTS
        # ====================================================

        html.Div(
            [

                # Chart 1
                html.Div(
                    [
                        dcc.Graph(
                            id="fee_distribution_graph",
                            config={
                                "displayModeBar": False
                            }
                        )
                    ],
                    className="chart-card"
                ),


                # Chart 2
                html.Div(
                    [
                        dcc.Graph(
                            id="average_fee_payment_by_distribution",
                            config={
                                "displayModeBar": False
                            }
                        )
                    ],
                    className="chart-card"
                )

            ],

            className="fees-chart-grid"
        ),


        # ====================================================
        # ADMISSION YEAR CHART
        # ====================================================

        html.Div(
            [
                dcc.Graph(
                    id="total_fee_payment_by_admission_year",
                    config={
                        "displayModeBar": False
                    }
                )
            ],

            className="chart-card mb-4"
        ),


        # ====================================================
        # STUDENT FEE TABLE
        # ====================================================

        html.Div(
            [

                html.Div(
                    [
                        html.H5(
                            "📋 Student Fee Details",
                            className="fw-bold mb-1"
                        ),

                        html.P(
                            "Use the table controls to sort and filter student records.",
                            className="text-muted mb-3"
                        )
                    ]
                ),


                dash_table.DataTable(

                    id="fees_main_table",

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
                            "name": "Admission Year",
                            "id": "Admission_Year"
                        },
                        {
                            "name": "Fees Paid (%)",
                            "id": "Fees_Paid_Percent"
                        },
                        {
                            "name": "Fee Status",
                            "id": "Fee_Status"
                        }
                    ],

                    sort_action="native",

                    filter_action="native",

                    page_action="native",

                    page_size=10,

                    style_table={
                        "overflowX": "auto"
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
                        "fontFamily": "Arial",
                        "fontSize": "14px"
                    },

                    style_data={
                        "backgroundColor": "white",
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
                                "filter_query": "{Fee_Status} = '100% Paid'"
                            },
                            "backgroundColor": "#dcfce7",
                            "color": "#166534"
                        },

                        {
                            "if": {
                                "filter_query": "{Fee_Status} = 'Below 50% Paid'"
                            },
                            "backgroundColor": "#fee2e2",
                            "color": "#991b1b"
                        }

                    ]
                )

            ],

            className="table-card"
        )

    ],

    className="fees-container"
)


# ============================================================
# CALLBACK
# ============================================================

@callback(

    Output(
        "average_fees_paid",
        "children"
    ),

    Output(
        "fully_paid_students",
        "children"
    ),

    Output(
        "partially_paid_students",
        "children"
    ),

    Output(
        "students_below_50",
        "children"
    ),

    Output(
        "fee_distribution_graph",
        "figure"
    ),

    Output(
        "average_fee_payment_by_distribution",
        "figure"
    ),

    Output(
        "total_fee_payment_by_admission_year",
        "figure"
    ),

    Output(
        "fees_main_table",
        "data"
    ),

    Input(
        "dropdown_filter_department",
        "value"
    ),

    Input(
        "dropdown_filter_course",
        "value"
    ),

    Input(
        "dropdown_filter_admission_year",
        "value"
    ),

    Input(
        "dropdown_filter_gender",
        "value"
    ),

    Input(
        "dropdown_filter_fee_status",
        "value"
    )
)


def update(
    dropdown_filter_department,
    dropdown_filter_course,
    dropdown_filter_admission_year,
    dropdown_filter_gender,
    dropdown_filter_fee_status
):

    # ========================================================
    # FILTER DATA
    # ========================================================

    filtered_df = dataframe.df.copy()


    if dropdown_filter_department:

        filtered_df = filtered_df[
            filtered_df["Department"]
            == dropdown_filter_department
        ]


    if dropdown_filter_course:

        filtered_df = filtered_df[
            filtered_df["Course"]
            == dropdown_filter_course
        ]


    if dropdown_filter_admission_year:

        filtered_df = filtered_df[
            filtered_df["Admission_Year"]
            == dropdown_filter_admission_year
        ]


    if dropdown_filter_gender:

        filtered_df = filtered_df[
            filtered_df["Gender"]
            == dropdown_filter_gender
        ]


    if dropdown_filter_fee_status:

        filtered_df = filtered_df[
            filtered_df["Fee_Status"]
            == dropdown_filter_fee_status
        ]


    # ========================================================
    # HANDLE EMPTY FILTER RESULT
    # ========================================================

    if filtered_df.empty:

        empty_fig = px.scatter(
            title="No data available for the selected filters"
        )

        empty_fig.update_layout(
            template="plotly_white"
        )

        return (
            "0.00%",
            "0",
            "0",
            "0",
            empty_fig,
            empty_fig,
            empty_fig,
            []
        )


    # ========================================================
    # KPI CALCULATIONS
    # ========================================================

    kpi_card_1 = (
        f"{filtered_df['Fees_Paid_Percent'].mean():.2f}%"
    )


    kpi_card_2 = str(
        len(
            filtered_df[
                filtered_df["Fees_Paid_Percent"] == 100
            ]
        )
    )


    kpi_card_3 = str(
        len(
            filtered_df[
                (filtered_df["Fees_Paid_Percent"] >= 50)
                &
                (filtered_df["Fees_Paid_Percent"] < 100)
            ]
        )
    )


    kpi_card_4 = str(
        len(
            filtered_df[
                filtered_df["Fees_Paid_Percent"] < 50
            ]
        )
    )


    # ========================================================
    # CHART 1
    # FEE STATUS DISTRIBUTION
    # ========================================================

    group_by_fee_distribution = (

        filtered_df
        .groupby("Fee_Status")["Student_ID"]
        .count()
        .reset_index()
    )


    fig_fee_distribution = px.bar(

        group_by_fee_distribution,

        x="Fee_Status",

        y="Student_ID",

        title="Fee Payment Distribution",

        labels={
            "Fee_Status": "Fee Status",
            "Student_ID": "Number of Students"
        },

        text="Student_ID",

        color="Fee_Status"
    )


    fig_fee_distribution.update_traces(
        textposition="outside"
    )


    fig_fee_distribution.update_layout(
        template="plotly_white",
        height=400,
        margin=dict(
            l=40,
            r=30,
            t=70,
            b=40
        ),
        showlegend=False
    )


    # ========================================================
    # CHART 2
    # AVERAGE FEE BY DEPARTMENT
    # ========================================================

    group_by_department_average_fee = (

        filtered_df
        .groupby("Department")["Fees_Paid_Percent"]
        .mean()
        .reset_index()
    )


    fig_department_average_fee = px.bar(

        group_by_department_average_fee,

        x="Department",

        y="Fees_Paid_Percent",

        title="Average Fee Payment by Department",

        labels={
            "Department": "Department",
            "Fees_Paid_Percent": "Average Fee Paid (%)"
        },

        text="Fees_Paid_Percent",

        color="Department"
    )


    fig_department_average_fee.update_traces(

        textposition="outside",

        texttemplate="%{text:.2f}%"
    )


    fig_department_average_fee.update_layout(

        template="plotly_white",

        height=400,

        margin=dict(
            l=40,
            r=30,
            t=70,
            b=40
        ),

        showlegend=False,

        yaxis=dict(
            range=[0, 100]
        )
    )


    # ========================================================
    # CHART 3
    # AVERAGE FEE BY ADMISSION YEAR
    # ========================================================

    group_by_admission_year_average_fee = (

        filtered_df
        .groupby("Admission_Year")["Fees_Paid_Percent"]
        .mean()
        .reset_index()
    )


    fig_admission_year_average_fee = px.line(

        group_by_admission_year_average_fee,

        x="Admission_Year",

        y="Fees_Paid_Percent",

        title="Average Fee Payment by Admission Year",

        labels={
            "Admission_Year": "Admission Year",
            "Fees_Paid_Percent": "Average Fee Paid (%)"
        },

        markers=True
    )


    fig_admission_year_average_fee.update_traces(

        text=group_by_admission_year_average_fee[
            "Fees_Paid_Percent"
        ],

        texttemplate="%{text:.2f}%",

        textposition="top center"
    )


    fig_admission_year_average_fee.update_layout(

        template="plotly_white",

        height=400,

        margin=dict(
            l=40,
            r=30,
            t=70,
            b=40
        ),

        yaxis=dict(
            range=[0, 100]
        )
    )


    # ========================================================
    # TABLE DATA
    # ========================================================

    table_data = filtered_df.to_dict(
        "records"
    )


    # ========================================================
    # RETURN EVERYTHING
    # ========================================================

    return (

        kpi_card_1,

        kpi_card_2,

        kpi_card_3,

        kpi_card_4,

        fig_fee_distribution,

        fig_department_average_fee,

        fig_admission_year_average_fee,

        table_data
    )