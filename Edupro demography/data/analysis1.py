import pandas as pd

file_path = file_path = "EduPro Online Platform (1).xlsx"

users = pd.read_excel(file_path, sheet_name="Users")
courses = pd.read_excel(file_path, sheet_name="Courses")
transactions = pd.read_excel(file_path, sheet_name="Transactions")

# Merge Users with Transactions
df = transactions.merge(
    users,
    on="UserID",
    how="left"
)

# Merge Courses
df = df.merge(
    courses,
    on="CourseID",
    how="left"
)

print("Combined Dataset:")
print(df.head())

print("\nCombined Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())