import pandas as pd

df = pd.read_csv("student_data.csv")
print(df.head(10))

total_student = df.shape[0]
average_attendnce = df["Attendance_Percent"].mean()
average_total_score = df["Total_Score"].mean()
pass_rate = (len(df[df["Pass_Status"] == "Pass"])/total_student)*100
placement_rate = (len(df[df["Placement_Status"] == "Placed"])/total_student)*100
average_package = df["Placement_Package_LPA"].mean()

print(placement_rate)

print(df.columns)
