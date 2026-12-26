
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("../Dataset/expense_data.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Category-wise expenses
category_expense = df.groupby("Category")["Amount"].sum()

# 1. Bar Chart
plt.figure(figsize=(9, 5))
category_expense.plot(kind="bar")
plt.title("Category-wise Expenses")
plt.xlabel("Category")
plt.ylabel("Amount (Rs.)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../Excel/category_expenses.png")
plt.show()

# 2. Pie Chart
plt.figure(figsize=(7, 7))
category_expense.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Expense Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("../Excel/expense_distribution.png")
plt.show()

# 3. Daily Expense Line Chart
daily_expense = df.groupby("Date")["Amount"].sum()

plt.figure(figsize=(10, 5))
daily_expense.plot(kind="line", marker="o")
plt.title("Daily Expense Trend")
plt.xlabel("Date")
plt.ylabel("Amount (Rs.)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../Excel/daily_expenses.png")
plt.show()

print("All three expense charts created successfully!")
