import pandas as pd
import plotly.express as px
from dash import (Dash, Input, Output, callback, dash_table, dcc, html,
                  register_page)

import dataframe

register_page(
    __name__ , 
    path = "/performance",
    name = "performance",
    title = "Dashboard Performance"
)

layout = html.Div(
    [
        # ==========================================
        # PAGE HEADER
        # ==========================================

        html.Div(
            [
                html.H1(
                    "📊 Academic Performance",
                    className="performance-title"
                ),

                html.P(
                    "Analyze student academic performance, scores, attendance and grades.",
                    className="performance-subtitle"
                )
            ],
            className="performance-header"
        ),

        # ==========================================
        # FILTER SECTION
        # ==========================================

        html.Div(
            [
                html.H3(
                    "🔎 Filter Performance",
                    className="section-title"
                ),

                html.Div(
                    [
                        dcc.Dropdown(
                            id="dropdown_department",
                            options=[
                                {"label": col, "value": col}
                                for col in dataframe.df["Department"].unique()
                            ],
                            placeholder="Select Department",
                            clearable=True,
                            className="performance-dropdown"
                        ),

                        dcc.Dropdown(
                            id="dropdown_course",
                            options=[
                                {"label": col, "value": col}
                                for col in dataframe.df["Course"].unique()
                            ],
                            placeholder="Select Course",
                            clearable=True,
                            className="performance-dropdown"
                        ),

                        dcc.Dropdown(
                            id="dropdown_gender",
                            options=[
                                {"label": col, "value": col}
                                for col in dataframe.df["Gender"].unique()
                            ],
                            placeholder="Select Gender",
                            clearable=True,
                            className="performance-dropdown"
                        ),

                        dcc.Dropdown(
                            id="dropdown_admission_year",
                            options=[
                                {"label": col, "value": col}
                                for col in dataframe.df["Admission_Year"].unique()
                            ],
                            placeholder="Select Admission Year",
                            clearable=True,
                            className="performance-dropdown"
                        ),

                        dcc.Dropdown(
                            id="dropdown_grade",
                            options=[
                                {"label": col, "value": col}
                                for col in dataframe.df["Grade"].unique()
                            ],
                            placeholder="Select Grade",
                            clearable=True,
                            className="performance-dropdown"
                        ),

                        dcc.Dropdown(
                            id="dropdown_pass_status",
                            options=[
                                {"label": col, "value": col}
                                for col in dataframe.df["Pass_Status"].unique()
                            ],
                            placeholder="Select Pass Status",
                            clearable=True,
                            className="performance-dropdown"
                        )
                    ],
                    className="performance-filter-grid"
                )
            ],
            className="performance-filter-card"
        ),

        # ==========================================
        # KPI CARDS
        # ==========================================

        html.Div(
            [
                html.Div(
                    [
                        html.Div("📅", className="performance-kpi-icon"),
                        html.P(
                            "Average Attendance",
                            className="performance-kpi-title"
                        ),
                        html.H3(
                            id="average_attendance_kpi"
                        )
                    ],
                    className="performance-kpi-card"
                ),

                html.Div(
                    [
                        html.Div("📝", className="performance-kpi-icon"),
                        html.P(
                            "Average Assignment",
                            className="performance-kpi-title"
                        ),
                        html.H3(
                            id="average_assignment_score_kpi"
                        )
                    ],
                    className="performance-kpi-card"
                ),

                html.Div(
                    [
                        html.Div("📖", className="performance-kpi-icon"),
                        html.P(
                            "Average Midterm",
                            className="performance-kpi-title"
                        ),
                        html.H3(
                            id="average_midterm_score_kpi"
                        )
                    ],
                    className="performance-kpi-card"
                ),

                html.Div(
                    [
                        html.Div("🎯", className="performance-kpi-icon"),
                        html.P(
                            "Average Final Exam",
                            className="performance-kpi-title"
                        ),
                        html.H3(
                            id="average_final_exam_score_kpi"
                        )
                    ],
                    className="performance-kpi-card"
                ),

                html.Div(
                    [
                        html.Div("💡", className="performance-kpi-icon"),
                        html.P(
                            "Average Project",
                            className="performance-kpi-title"
                        ),
                        html.H3(
                            id="average_project_score_kpi"
                        )
                    ],
                    className="performance-kpi-card"
                ),

                html.Div(
                    [
                        html.Div("🏆", className="performance-kpi-icon"),
                        html.P(
                            "Average Total Score",
                            className="performance-kpi-title"
                        ),
                        html.H3(
                            id="average_total_score_kpi"
                        )
                    ],
                    className="performance-kpi-card"
                )
            ],
            className="performance-kpi-grid"
        ),

        # ==========================================
        # GRAPHS
        # ==========================================

        html.Div(
            [
                html.Div(
                    dcc.Graph(
                        id="score_by_subject_graph",
                        config={"displayModeBar": False}
                    ),
                    className="performance-graph-card"
                ),

                html.Div(
                    dcc.Graph(
                        id="grade_distribution_graph",
                        config={"displayModeBar": False}
                    ),
                    className="performance-graph-card"
                ),

                html.Div(
                    dcc.Graph(
                        id="attendance_vs_total_score",
                        config={"displayModeBar": False}
                    ),
                    className="performance-graph-card"
                ),

                html.Div(
                    dcc.Graph(
                        id="average_total_score_by_department",
                        config={"displayModeBar": False}
                    ),
                    className="performance-graph-card"
                ),

                html.Div(
                    dcc.Graph(
                        id="average_total_score_by_admission_year",
                        config={"displayModeBar": False}
                    ),
                    className="performance-graph-card"
                )
            ],
            className="performance-graph-grid"
        ),

        # ==========================================
        # TABLE
        # ==========================================

        html.Div(
            [
                html.H3(
                    "📋 Student Performance Details",
                    className="section-title"
                ),

                dash_table.DataTable(
                    id="performance_main_table",

                    data=dataframe.df.to_dict("records"),

                    columns=[
                        {"name": "Student ID", "id": "Student_ID"},
                        {"name": "Student Name", "id": "Student_Name"},
                        {"name": "Department", "id": "Department"},
                        {"name": "Attendance %", "id": "Attendance_Percent"},
                        {"name": "Assignment", "id": "Assignment_Score"},
                        {"name": "Midterm", "id": "Midterm_Score"},
                        {"name": "Final Exam", "id": "Final_Exam_Score"},
                        {"name": "Project", "id": "Project_Score"},
                        {"name": "Total Score", "id": "Total_Score"},
                        {"name": "Grade", "id": "Grade"},
                        {"name": "Pass Status", "id": "Pass_Status"}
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
                            "if": {"row_index": "odd"},
                            "backgroundColor": "#f8fafc"
                        },
                        {
                            "if": {"state": "active"},
                            "backgroundColor": "#eff6ff",
                            "border": "1px solid #2563eb"
                        }
                    ]
                )
            ],
            className="performance-table-card"
        )
    ],
    className="performance-container"
)


@callback(
    Output("average_attendance_kpi" , "children"),
    Output("average_assignment_score_kpi" , "children"),
    Output("average_midterm_score_kpi" , "children"),
    Output("average_final_exam_score_kpi" , "children"),
    Output("average_project_score_kpi" , "children"),
    Output("average_total_score_kpi" , "children"),


    Output("score_by_subject_graph" , "figure"),
    Output("grade_distribution_graph" , "figure"),
    Output("attendance_vs_total_score" , "figure"),
    Output("average_total_score_by_department" , "figure"),
    Output("average_total_score_by_admission_year", "figure"),
    Output("performance_main_table" , "data"),

    Input("dropdown_department" , "value"),
    Input("dropdown_course" , "value"),
    Input("dropdown_gender" , "value"),
    Input("dropdown_admission_year" , "value"),
    Input("dropdown_grade" , "value"),
    Input("dropdown_pass_status" , "value"),
)
def update(dropdown_department , dropdown_course , dropdown_gender , dropdown_admission_year , dropdown_grade , dropdown_pass_status):
    filtered_df = dataframe.df.copy()
    if dropdown_department:
        filtered_df = filtered_df[filtered_df["Department"] == dropdown_department ]
    if dropdown_course:
        filtered_df = filtered_df[filtered_df["Course"] == dropdown_course ]
    if dropdown_gender:
        filtered_df = filtered_df[filtered_df["Gender"] == dropdown_gender ]
    if dropdown_admission_year:
        filtered_df = filtered_df[filtered_df["Admission_Year"] == dropdown_admission_year ]
    if dropdown_grade:
        filtered_df = filtered_df[filtered_df["Grade"] == dropdown_grade ]
    if dropdown_pass_status:
        filtered_df = filtered_df[filtered_df["Pass_Status"] == dropdown_pass_status ]

    kpi_card_1 = f"{filtered_df["Attendance_Percent"].mean():.2f}"
    kpi_card_2 = f'{filtered_df["Assignment_Score"].mean():.2f}'
    kpi_card_3 = f'{filtered_df["Midterm_Score"].mean():.2f}',
    kpi_card_4 = f'{filtered_df["Final_Exam_Score"].mean():.2f}'
    kpi_card_5 = f'{filtered_df["Project_Score"].mean():.2f}'
    kpi_card_6 = f'{filtered_df["Total_Score"].mean():.2f}'

    subject_avg_scores = pd.DataFrame(
        {
            "Subjects":["Assignment" , "Midterm" , "Final Exam" , "Project"],
            "Average_Score":[filtered_df["Assignment_Score"].mean() , filtered_df["Midterm_Score"].mean() , filtered_df["Final_Exam_Score"].mean() , filtered_df["Project_Score"].mean()]
        }
    )

    fig_score_by_subject = px.bar(
        subject_avg_scores,
        x = "Subjects",
        y = "Average_Score",
        title="Score by Subject",
        labels={
            "Subjects":"Subject",
            "Average_Score":"Average_Score"
        },
        text="Average_Score",
        color="Subjects"
    )
    fig_score_by_subject.update_traces(
        texttemplate = "%{text:.2f}",
        textposition = "outside"
    )

    group_by_grade = filtered_df.groupby(["Grade"])["Student_ID"].count().reset_index()
    fig_group_distribution = px.bar(
        group_by_grade , 
        x = "Grade",
        y = "Student_ID",
        title = "Grade Distribution",
        labels={
            "Student_ID":"No of Students"
        },
        text = "Student_ID",
        color = "Grade"
    )
    fig_group_distribution.update_traces(
        textposition = "outside"
    )

    fig_attendance_vs_total_score = px.scatter(
        filtered_df,
        x = "Attendance_Percent", 
        y = "Total_Score",
        title="Attendance vs Total Score"
    )

    group_by_department = filtered_df.groupby(["Department"])["Total_Score"].mean().reset_index()
    fig_average_total_score_by_department = px.bar(
        group_by_department,
        x = "Department",
        y = "Total_Score",
        title = "Average score by Department",
        text = "Total_Score",
        labels={
            "Total_Score":"Average Score"
        },
        color = "Department"
    )
    fig_average_total_score_by_department.update_traces(
        textposition = "outside",
        texttemplate = "%{text:.2f}"
    )

    group_by_admission_year = filtered_df.groupby(["Admission_Year"])["Total_Score"].mean().reset_index()
    fig_average_total_score_by_admission_year = px.line(
        group_by_admission_year,
        x = "Admission_Year",
        y = "Total_Score",
        labels={
            "Total_Score":"Average Score",
            "Admission_Year":"Admission Year"
        }
    )

    data = filtered_df.to_dict("records")



    return kpi_card_1 , kpi_card_2 ,kpi_card_3 , kpi_card_4, kpi_card_5 , kpi_card_6 ,fig_score_by_subject ,  fig_group_distribution , fig_attendance_vs_total_score , fig_average_total_score_by_department , fig_average_total_score_by_admission_year , data


