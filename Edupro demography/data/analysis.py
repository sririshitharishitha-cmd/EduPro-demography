import pandas as pd

file_path = "C:/Users/atlas/OneDrive/Desktop/Edupro demography/EduPro Online Platform (1).xlsx"

users = pd.read_excel(file_path, sheet_name="Users")
courses = pd.read_excel(file_path, sheet_name="Courses")
transactions = pd.read_excel(file_path, sheet_name="Transactions")

print("\nUSERS")
print(users.head())
print(users.shape)
print(users.columns.tolist())

print("\nCOURSES")
print(courses.head())
print(courses.shape)
print(courses.columns.tolist())

print("\nTRANSACTIONS")
print(transactions.head())
print(transactions.shape)
print(transactions.columns.tolist())

print("\nMISSING VALUES")

print("Users:")
print(users.isnull().sum())

print("\nCourses:")
print(courses.isnull().sum())

print("\nTransactions:")
print(transactions.isnull().sum())