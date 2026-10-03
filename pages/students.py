import dataframe 
import pandas as pd 
import plotly.express as px 
from dash import Dash, register_page, dcc, html, callback, Input, Output, dash_table 
 
register_page( 
    __name__, 
    path="/students", 
    name="Students", 
    title="Dashboard Students" 
) 
 
layout = html.Div( 
    [ 
        # =========================
        # PAGE HEADER
        # =========================
        html.Div( 
            [
                html.H2(
                    "👨‍🎓 Students",
                    className="students-page-title"
                ),
                html.P(
                    "Explore individual student information",
                    className="students-page-subtitle"
                )
            ],
            className="students-page-header"
        ),

        # =========================
        # FILTER SECTION
        # =========================
        html.Div(
            [
                html.H4(
                    "🔎 Filter Students",
                    className="filter-title"
                ),

                html.Div(
                    [
                        dcc.Dropdown( 
                            id="dropdown_department", 
                            options=[
                                {"label": val, "value": val}
                                for val in dataframe.df["Department"].unique()
                            ], 
                            placeholder="Select Department", 
                            clearable=True,
                            className="student-dropdown"
                        ),

                        dcc.Dropdown( 
                            id="dropdown_course", 
                            options=[
                                {"label": val, "value": val}
                                for val in dataframe.df["Course"].unique()
                            ], 
                            placeholder="Select Course", 
                            clearable=True,
                            className="student-dropdown"
                        ),

                        dcc.Dropdown( 
                            id="dropdown_gender", 
                            options=[
                                {"label": val, "value": val}
                                for val in dataframe.df["Gender"].unique()
                            ], 
                            placeholder="Select Gender", 
                            clearable=True,
                            className="student-dropdown"
                        ),

                        dcc.Dropdown( 
                            id="dropdown_city", 
                            options=[
                                {"label": val, "value": val}
                                for val in dataframe.df["City"].unique()
                            ], 
                            placeholder="Select City", 
                            clearable=True,
                            className="student-dropdown"
                        ),

                        dcc.Dropdown( 
                            id="admission_year", 
                            options=[
                                {"label": val, "value": val}
                                for val in dataframe.df["Admission_Year"].unique()
                            ], 
                            placeholder="Select Admission Year", 
                            clearable=True,
                            className="student-dropdown"
                        ),

                        dcc.Dropdown( 
                            id="pass_status", 
                            options=[
                                {"label": val, "value": val}
                                for val in dataframe.df["Pass_Status"].unique()
                            ], 
                            placeholder="Select Pass Status", 
                            clearable=True,
                            className="student-dropdown"
                        ),

                        dcc.Dropdown( 
                            id="placement_status", 
                            options=[
                                {"label": val, "value": val}
                                for val in dataframe.df["Placement_Status"].unique()
                            ], 
                            placeholder="Select Placement Status", 
                            clearable=True,
                            className="student-dropdown"
                        )
                    ],
                    className="student-filter-grid"
                )
            ],
            className="student-filter-card"
        ),

        # =========================
        # GRAPHS
        # =========================
        html.Div( 
            [
                html.Div(
                    dcc.Graph( 
                        id="graph_students_by_department_in_students_page"
                    ),
                    className="student-graph-card"
                ),

                html.Div(
                    dcc.Graph( 
                        id="graph_students_by_gender_in_students_page"
                    ),
                    className="student-graph-card"
                ),

                html.Div(
                    dcc.Graph( 
                        id="graph_students_by_course_in_students_page"
                    ),
                    className="student-graph-card"
                ),

                html.Div(
                    dcc.Graph( 
                        id="graph_students_by_city_in_students_page"
                    ),
                    className="student-graph-card"
                )
            ], 
            className="student-graphs-grid"
        ),

        # TABLE CONTENT
        
        html.Div(
            [
                html.H4(
                    "📋 Student Details",
                    className="student-table-title"
                ),

                dash_table.DataTable(
                    id="main_table",

                    data=dataframe.df.to_dict("records"),

                    columns=[
                        {"name":"Student_ID", "id":"Student_ID"},
                        {"name":"Student_Name", "id":"Student_Name"},
                        {"name":"Gender", "id":"Gender"},
                        {"name":"Age", "id":"Age"},
                        {"name":"City", "id":"City"},
                        {"name":"Course", "id":"Course"},
                        {"name":"Department", "id":"Department"},
                        {"name":"Admission_Year", "id":"Admission_Year"},
                        {"name":"Pass_Status", "id":"Pass_Status"},
                        {"name":"Placement_Status", "id":"Placement_Status"},
                    ],

                    page_size=10,
                    sort_action="native",
                    filter_action="native",

                    style_table={
                        "overflowX": "auto",
                        "overflowY": "hidden",
                        "borderRadius": "12px",
                        "overflow": "auto",
                        "width": "100%",
                        "minWidth": "100%"
                    },

                    style_header={
                        "backgroundColor": "#0f172a",
                        "color": "white",
                        "fontWeight": "700",
                        "textAlign": "center",
                        "padding": "12px",
                        "whiteSpace": "nowrap"
                    },

                    style_cell={
                        "textAlign": "center",
                        "padding": "11px",
                        "fontSize": "14px",
                        "border": "1px solid #e5e7eb",

                        # Important for horizontal scrolling
                        "minWidth": "130px",
                        "width": "130px",
                        "maxWidth": "200px",

                        "whiteSpace": "normal",
                        "overflow": "hidden",
                        "textOverflow": "ellipsis"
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
            ]
        )
    ],
    className="students-container"
)
 
@callback( 
    Output("graph_students_by_department_in_students_page", "figure"), 
    Output("graph_students_by_gender_in_students_page", "figure"), 
    Output("graph_students_by_course_in_students_page", "figure"), 
    Output("graph_students_by_city_in_students_page", "figure"), 
    Output("main_table", "data"), 
 
    Input("dropdown_department", "value"), 
    Input("dropdown_course", "value"), 
    Input("dropdown_gender", "value"), 
    Input("dropdown_city", "value"), 
    Input("admission_year", "value"), 
    Input("pass_status", "value"), 
    Input("placement_status", "value") 
) 
 
def update(
    dropdown_department,
    dropdown_course,
    dropdown_gender,
    dropdown_city,
    admission_year,
    pass_status,
    placement_status
): 
    filtered_df = dataframe.df.copy() 

    if dropdown_department: 
        filtered_df = filtered_df[
            filtered_df["Department"] == dropdown_department
        ]

    if dropdown_course: 
        filtered_df = filtered_df[
            filtered_df["Course"] == dropdown_course
        ]

    if dropdown_gender: 
        filtered_df = filtered_df[
            filtered_df["Gender"] == dropdown_gender
        ]

    if dropdown_city: 
        filtered_df = filtered_df[
            filtered_df["City"] == dropdown_city
        ]

    if admission_year: 
        filtered_df = filtered_df[
            filtered_df["Admission_Year"] == admission_year
        ]

    if pass_status: 
        filtered_df = filtered_df[
            filtered_df["Pass_Status"] == pass_status
        ]

    if placement_status: 
        filtered_df = filtered_df[
            filtered_df["Placement_Status"] == placement_status
        ]

    df1 = filtered_df.groupby(["Department"])["Student_ID"].count().reset_index() 

    fig1 = px.bar( 
        df1, 
        x="Department", 
        y="Student_ID", 
        text="Student_ID", 
        title="Department Vs Number of Students", 
        labels={
            "Student_ID": "No of Students"
        }
    ) 

    fig1.update_traces( 
        textposition="outside", 
        marker_color="green"
    ) 
 
    df2 = filtered_df.groupby(["Gender"])["Student_ID"].count().reset_index() 

    fig2 = px.bar( 
        df2, 
        x="Gender", 
        y="Student_ID", 
        text="Student_ID", 
        title="Gender Vs Number of Students", 
        labels={
            "Student_ID": "No of Students"
        }
    ) 

    fig2.update_traces( 
        textposition="outside", 
        marker_color="red"
    ) 
 
    df3 = filtered_df.groupby(["Course"])["Student_ID"].count().reset_index() 

    fig3 = px.bar( 
        df3, 
        x="Course", 
        y="Student_ID", 
        text="Student_ID", 
        title="Course Vs Number of Students", 
        labels={
            "Student_ID": "No of Students"
        }
    ) 

    fig3.update_traces( 
        textposition="outside", 
        marker_color="blue"
    ) 
 
    df4 = filtered_df.groupby(["City"])["Student_ID"].count().reset_index() 

    fig4 = px.bar( 
        df4, 
        x="City", 
        y="Student_ID", 
        title="City Vs No of Students", 
        text="Student_ID", 
        labels={
            "Student_ID": "No of Students"
        }
    ) 

    fig4.update_traces( 
        textposition="outside", 
        marker_color="brown"
    ) 
 
    data = filtered_df.to_dict("records") 

    return fig1, fig2, fig3, fig4, data


