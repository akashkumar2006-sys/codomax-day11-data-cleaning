# ==========================================
# Codomax AI/ML Internship - Day 11
# Topic: Data Cleaning & Preprocessing
# Author: Akash Kumar Jha
# ==========================================

import pandas as pd

print("=" * 60)
print("     DATA CLEANING & PREPROCESSING - DAY 11")
print("=" * 60)

# Load Dataset
df = pd.read_csv("employee_data.csv")

print("\nOriginal Dataset\n")
print(df)

# Missing Values
print("\nMissing Values\n")
print(df.isnull().sum())

# Fill Missing Age
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Fill Missing Salary
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

print("\nCleaned Dataset\n")
print(df)

# Save Cleaned Dataset
df.to_csv("cleaned_employee_data.csv", index=False)

print("\nAverage Salary:", round(df["Salary"].mean(), 2))
print("Highest Salary:", df["Salary"].max())
print("Lowest Salary:", df["Salary"].min())

print("\nCleaned dataset saved successfully.")

print("\nProgram Executed Successfully ✅")
print("=" * 60)
