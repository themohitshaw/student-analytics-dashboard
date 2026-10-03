import pandas as pd

df = pd.read_csv("student_data.csv")


total_student = df.shape[0]
average_attendnce = df["Attendance_Percent"].mean()
average_total_score = df["Total_Score"].mean()
pass_rate = (len(df[df["Pass_Status"] == "Pass"])/total_student)*100
placement_rate = (len(df[df["Placement_Status"] == "Placed"])/total_student)*100
average_package = df["Placement_Package_LPA"].mean()

def function_of_fees_category(fees_per_student):
    if fees_per_student == 100:
        return "100% Paid"
    elif fees_per_student >= 75:
        return "75-99% Paid"
    elif fees_per_student >= 50:
        return "50-74% Paid"
    elif fees_per_student<50:
        return "Below 50% Paid"

df["Fee_Status"] = df["Fees_Paid_Percent"].apply(function_of_fees_category)



print(df.columns)
print(df.head(5))
print(df["Fees_Paid_Percent"].isnull().sum())
print(df["Fee_Status"].isnull().sum())
