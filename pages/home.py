import dataframe
import pandas as pd
import plotly.express as px
from dash import html, register_page , callback , Input , Output , dcc , dash_table


# Register Home Page

register_page(
    __name__,
    path="/",
    name="Home",
    title="Dashboard Home"
)


# Home Page Layout

layout = html.Div(
    [
        # Page Header
        html.Div(
            [
                html.H1(
                    "Dashboard Overview",
                    className="display-6 fw-bold text-white mb-2"
                ),

                html.P(
                    "Student Performance & Placement Analysis",
                    className="text-white-50 fs-5 mb-0"
                )
            ],
            className="home-header text-center shadow-sm"
        ),


        # KPI Cards

        html.Div(
            [
                # Total Students
                html.Div(
                    [
                        html.Div(
                            "👨‍🎓",
                            className="kpi-icon"
                        ),
                        
                        html.P(
                            "Total Students",
                            className="kpi-title"
                        ),

                        html.H2(
                            f"{dataframe.total_student}",
                            className="kpi-value text-primary"
                        )
                    ],
                    className="kpi-card shadow-sm"
                ),


                # Average Attendance
                html.Div(
                    [
                        html.Div(
                            "📅",
                            className="kpi-icon"
                        ),

                        html.P(
                            "Average Attendance",
                            className="kpi-title"
                        ),

                        html.H2(
                            f"{dataframe.average_attendnce:.2f}%",
                            className="kpi-value text-success"
                        )
                    ],
                    className="kpi-card shadow-sm"
                ),


                # Average Total Score
                html.Div(
                    [
                        html.Div(
                            "📊",
                            className="kpi-icon"
                        ),

                        html.P(
                            "Average Total Score",
                            className="kpi-title"
                        ),

                        html.H2(
                            f"{dataframe.average_total_score:.2f}",
                            className="kpi-value text-info"
                        )
                    ],
                    className="kpi-card shadow-sm"
                ),


                # Pass Rate
                html.Div(
                    [
                        html.Div(
                            "✅",
                            className="kpi-icon"
                        ),

                        html.P(
                            "Pass Rate",
                            className="kpi-title"
                        ),

                        html.H2(
                            f"{dataframe.pass_rate:.2f}%",
                            className="kpi-value text-warning"
                        )
                    ],
                    className="kpi-card shadow-sm"
                ),


                # Placement Rate
                html.Div(
                    [
                        html.Div(
                            "💼",
                            className="kpi-icon"
                        ),

                        html.P(
                            "Placement Rate",
                            className="kpi-title"
                        ),

                        html.H2(
                            f"{dataframe.placement_rate:.2f}%",
                            className="kpi-value text-danger"
                        )
                    ],
                    className="kpi-card shadow-sm"
                ),


                # Average Package
                html.Div(
                    [
                        html.Div(
                            "💰",
                            className="kpi-icon"
                        ),

                        html.P(
                            "Average Package",
                            className="kpi-title"
                        ),

                        html.H2(
                            f"{dataframe.average_package:.2f} LPA",
                            className="kpi-value text-dark"
                        )
                    ],
                    className="kpi-card shadow-sm"
                )

            ],

            className="kpi-grid"
        ),


        html.Div(
            [
                dcc.Graph(
                    id = "graph_student_by_department"
                ),
                dcc.Graph(
                    id = "graph_student_by_admission_year"
                ),
                dcc.Graph(
                    id = "graph_pass_vs_fail"
                ),
                dcc.Graph(
                    id = "graph_placement_status"
                )
            ]
        ),

        html.Div(
            [
                html.Div(
                    id = "overall_summary_table"
                    "Overall Summary Table",
                ),
                dash_table.DataTable(
                    columns = [
                        {
                            "name": "Metric",
                            "id":"metric"
                        },
                        {
                            "name": "Value",
                            "id" : "value"
                        }
                    ],
                    data = [
                        {
                            "metric":"Total Students",
                            "value":f"{dataframe.total_student}"
                        },
                        {
                            "metric":"Average Score",
                            "value":f"{dataframe.average_total_score:.2f}%"
                        },
                        {
                            "metric":"Pass Rate",
                            "value":f"{dataframe.pass_rate:.2f}%"
                        },
                        {
                            "metric":"Placement Rate",
                            "value":f"{dataframe.placement_rate:.2f}%"
                        },
                        {
                            "metric": "Average Package",
                            "value":f"{dataframe.average_package:.2f} LPA"
                        }
                    ],
                    style_table={
                        "overflowx":"auto"
                    },
                    style_cell={
                        "text-align":"center"
                    }
                )
            ]
        ),

        # Dashboard Information

        html.Div(
            [
                html.H3(
                    "📌 Dashboard Overview",
                    className="fw-bold mb-3"
                ),

                html.P(
                    "This dashboard provides an interactive analysis "
                    "of student academic performance, placement, fees "
                    "and scholarship information.",
                    className="text-muted fs-5"
                ),

                html.H5(
                    "Available Analysis",
                    className="fw-bold mt-4 mb-3"
                ),

                html.Ul(
                    [
                        html.Li("Student information and demographics"),
                        html.Li("Academic performance analysis"),
                        html.Li("Placement and package analysis"),
                        html.Li("Fee payment analysis"),
                        html.Li("Scholarship analysis")
                    ],
                    className="text-muted"
                )
            ],

            className="info-card shadow-sm"
        )

    ],

    className="home-container"
)

@callback(
    Output("graph_student_by_department" , "figure"),
    Output("graph_student_by_admission_year" , "figure"),
    Output("graph_pass_vs_fail" , "figure"),
    Output("graph_placement_status" , "figure")
)
def update():
    filtered_df1 = dataframe.df.groupby(["Department" , "Gender"])["Student_ID"].count().reset_index()
    filtered_df2 = dataframe.df.groupby(['Admission_Year' , "Gender"])["Student_ID"].count().reset_index()
    filtered_df3 = dataframe.df.groupby(["Pass_Status"])['Student_ID'].count().reset_index()
    filtered_df4 = dataframe.df.groupby(["Placement_Status"])["Student_ID"].count().reset_index()

    fig1 = px.bar(
        filtered_df1,
        x = "Department",
        y = "Student_ID",
        color = "Gender",
        barmode= "group",
        text="Student_ID",
        title="Department vs No of Students",
        labels={
            "Student_ID":"No of Students"
        }
    )
    fig1.update_traces(
        textposition = "outside"
    )
    fig2 = px.bar(
        filtered_df2,
        x = "Admission_Year",
        y = "Student_ID",
        color = "Gender",
        barmode= "group",
        text="Student_ID",
        title="Admission year vs No of Students",
        labels={
            "Student_ID":"No of Students"
        }
    )
    fig2.update_traces(
        textposition = "outside"
    )
    fig3 = px.pie(
        filtered_df3,
        names = "Pass_Status",
        values = "Student_ID",
        title="Pass status vs No of Students"
    )
    fig4 = px.pie(
        filtered_df4,
        names="Placement_Status",
        values = "Student_ID",
        hole=0.6,
        title="Placement status vs No of Students"
    )

    return fig1 , fig2 , fig3 , fig4