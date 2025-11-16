import pandas as pd

file_path1 = r'C:\Users\shash\Downloads\employee.csv'
df1 = pd.read_csv(file_path1)

file_path2 = r'C:\Users\shash\Downloads\employee_salaries.csv'
df2 = pd.read_csv(file_path2)

print(df1.head())

print(df2.head())

def normalize_cols(df):
    new_cols = []
    for c in df.columns:
        nc = str(c).strip().lower().replace(" ", "_").replace("-", "_")
        nc = nc.strip("\ufeff")
        new_cols.append(nc)
    df.columns = new_cols

normalize_cols(df1)
normalize_cols(df2)


merged_df = pd.merge(df1, df2, on="employee_id", how="left")

merged_df["Employee_Id"] = merged_df["employee_id"]

merged_df["Employee_Name"] = (
    merged_df["employee_first_name"].astype(str).str.strip()
    + " "
    + merged_df["employee_last_name"].astype(str).str.strip()
)

merged_df["Employee_Age"] = merged_df["employee_age"]

merged_df["Employee_Gross_Salary"] = merged_df["employee_gross_salary"].astype(int)

merged_df["Employee_Net_Salary"] = (
    merged_df["employee_gross_salary"].astype(int)
    - merged_df["employee_taxes"].astype(int)
)

final = merged_df[
    [
        "Employee_Id",
        "Employee_Name",
        "Employee_Age",
        "Employee_Gross_Salary",
        "Employee_Net_Salary",
    ]
]

final.to_csv("employee_information.csv", index=False)

print(final)

