# employee-data-analysis-using-python
# 📊 Employee Data Analysis

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-purple?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-blue?logo=numpy)
![Status](https://img.shields.io/badge/Status-Completed-success)

## 📌 Project Overview

Employee Data Analysis is a Python-based project that analyzes employee records using Pandas and NumPy. The project collects employee information through user input and generates meaningful insights through statistical analysis, salary evaluation, and department-wise comparisons.

## 🎯 Project Objective

- Understand employee salary distribution.
- Analyze department-wise employee strength.
- Calculate total payroll and average salary.
- Identify highest and lowest-paid employees.
- Perform statistical analysis and data filtering.

## ✨ Key Features

- 📝 Dynamic employee data collection
- 📋 Dataset exploration
- 📈 Statistical summary
- 🏢 Department-wise employee count
- 💰 Salary distribution analysis
- 🧮 NumPy-based payroll calculations
- 🏆 Highest-paid employee identification
- 🔍 Salary-based employee filtering

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical calculations |

## 📂 Dataset Structure

| Column | Data Type | Description |
|--------|-----------|-------------|
| Emp_ID | Integer | Unique employee identifier |
| Name | String | Employee name |
| Department | String | Department name |
| Experience_yrs | Integer | Years of experience |
| Salary | Float | Employee salary |

## ⚙️ Analysis Performed

### 1. Exploratory Data Analysis (EDA)
- Display the first five employee records.
- Check dataset dimensions.
- Examine data types and non-null values.
- Generate descriptive statistics.

### 2. Department-wise Analysis
- Count employees in each department.
- Calculate average salary.
- Identify minimum and maximum salaries.

### 3. Payroll Analysis
- Calculate total payroll.
- Calculate average employee salary.
- Perform numerical operations using NumPy.

### 4. Employee Salary Insights
- Identify the highest-paid employee.
- Identify the lowest-paid employee.
- Filter employees based on a user-defined salary threshold.

## 🚀 Installation & Execution

### Step 1: Clone the Repository

```bash
git clone <repository-url>
```

### Step 2: Install Dependencies

```bash
pip install pandas numpy
```

### Step 3: Run the Project

```bash
python employee_analysis.py
```

### Step 4: Enter Employee Details

Provide employee information when prompted and explore the generated analysis.

## 📚 Functions Used

| Function | Purpose |
|----------|---------|
| `head()` | Display initial records |
| `shape` | Check dataset dimensions |
| `info()` | Inspect dataset information |
| `describe()` | Generate statistical summaries |
| `value_counts()` | Count department-wise employees |
| `groupby()` | Group records by department |
| `agg()` | Perform multiple aggregations |
| `round()` | Round decimal values |
| `to_numpy()` | Convert data into NumPy arrays |
| `np.sum()` | Calculate total payroll |
| `np.mean()` | Calculate average salary |
| `idxmax()` | Find the highest value's index |
| `idxmin()` | Find the lowest value's index |
| `loc[]` | Retrieve specific records |

## 📊 Project Workflow

```text
User Input
    ↓
Data Collection
    ↓
DataFrame Creation
    ↓
Exploratory Data Analysis
    ↓
Statistical Analysis
    ↓
Department-wise Analysis
    ↓
Payroll Calculation
    ↓
Salary Filtering
    ↓
Final Insights
```

## 🧠 Learning Outcomes

- Practical implementation of Pandas and NumPy.
- Understanding DataFrame operations.
- Performing statistical analysis.
- Applying data grouping and aggregation.
- Extracting meaningful insights from employee data.
- Implementing user-driven data analysis.

## 🔮 Future Enhancements

- [ ] CSV and Excel file integration
- [ ] Interactive data visualizations
- [ ] Streamlit-based dashboard
- [ ] Employee search functionality
- [ ] Input validation
- [ ] Duplicate employee ID detection
- [ ] Exportable analysis reports

## 👩‍💻 Author

**Diksha Gade**

🎓 BCA Student | Aspiring Data Analyst

💻 Python | Pandas | NumPy | SQL | Power BI

🔗 [GitHub](https://github.com/gadediksha)

---

⭐ If you find this project useful, consider giving it a star!
