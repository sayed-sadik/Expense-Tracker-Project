
import pandas as pd

# Load dataset
df = pd.read_csv("../Dataset/expense_data.csv")

# Calculate total expenses
total_expense = df["Amount"].sum()

# Calculate average expense
average_expense = df["Amount"].mean()

# Find highest expense
highest_expense = df["Amount"].max()

# Category-wise expenses
category_expense = df.groupby("Category")["Amount"].sum()

# Payment method analysis
payment_analysis = df.groupby("Payment_Method")["Amount"].sum()

# Display results
print("===== EXPENSE TRACKER ANALYSIS =====")

print("\nTotal Expenses: Rs.", total_expense)
print("Average Expense: Rs.", round(average_expense, 2))
print("Highest Expense: Rs.", highest_expense)

print("\n===== CATEGORY-WISE EXPENSES =====")
print(category_expense)

print("\n===== PAYMENT METHOD ANALYSIS =====")
print(payment_analysis)

print("\n===== HIGHEST EXPENSE RECORD =====")
print(df.loc[df["Amount"].idxmax()])
