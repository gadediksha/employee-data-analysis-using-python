# Employee Data Analysis Project

import numpy as np
import pandas as pd

# 1. User Input

emp_data = {
    "Emp_ID": [],
    "Name": [],
    "Department": [],
    "Experience_yrs": [],
    "Salary": []
}

n = int(input("Enter total number of employees: "))

for i in range(n):

    print(f"\nEnter details of Employee {i+1}")

    emp_data["Emp_ID"].append(int(input("Enter Employee ID: ")))
    emp_data["Name"].append(input("Enter Employee Name: "))
    emp_data["Department"].append(input("Enter Department: ").strip().upper())
    emp_data["Experience_yrs"].append(int(input("Enter Experience in Years: ")))
    emp_data["Salary"].append(float(input("Enter Salary: ")))

# 2. Create DataFrame

df = pd.DataFrame(emp_data)

# 3. Employee Records Exploration

print("\n***** First Records *****")
print(df.head())

print("\nDataset Shape (Rows, Columns):", df.shape)

print("\n***** Dataset Information *****")
df.info()

# 4. Statistical Summary

print("\n***** Statistical Summary *****")
print(df[["Experience_yrs", "Salary"]].describe().round(2))

# 5. Employee Count by Department

print("\n***** Employee Count by Department *****")
print(df["Department"].value_counts())

# 6. Department-wise Salary Analysis

print("\n***** Department-wise Salary Analysis *****")

dept_salary = df.groupby("Department")["Salary"].agg(
    ["count", "mean", "min", "max"]
)

print(dept_salary.round(2))

# 7. NumPy Payroll Insights

salaries_arr = df["Salary"].to_numpy()

print("\nTotal Monthly Payroll: Rs.", np.sum(salaries_arr))
print("Average Salary: Rs.", round(np.mean(salaries_arr), 2))

# 8. Highest Paid Employee

top_emp = df.loc[df["Salary"].idxmax()]

print(f"\nHighest Paid: {top_emp['Name']} "
      f"({top_emp['Department']}) - Rs. {top_emp['Salary']}")

# 9. Lowest Paid Employee

low_emp = df.loc[df["Salary"].idxmin()]

print(f"\nLowest Paid: {low_emp['Name']} "
      f"({low_emp['Department']}) - Rs. {low_emp['Salary']}")

# 10. Filter Employees by User Input

salary_limit = float(input("\nEnter minimum salary to filter: "))

print(f"\n***** Employees Earning >= {salary_limit} *****")

print(df[df["Salary"] >= salary_limit][
    ["Emp_ID", "Name", "Department", "Salary"]
])
