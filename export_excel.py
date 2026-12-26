
import pandas as pd

# Load expense dataset
df = pd.read_csv("../Dataset/expense_data.csv")

# Convert date column
df["Date"] = pd.to_datetime(df["Date"])

# Create summaries
category_summary = df.groupby(
    "Category"
)["Amount"].sum().reset_index()

payment_summary = df.groupby(
    "Payment_Method"
)["Amount"].sum().reset_index()

daily_summary = df.groupby(
    "Date"
)["Amount"].sum().reset_index()

# Overall summary
overall_summary = pd.DataFrame({
    "Metric": [
        "Total Expenses",
        "Average Expense",
        "Highest Expense",
        "Total Transactions"
    ],
    "Value": [
        df["Amount"].sum(),
        round(df["Amount"].mean(), 2),
        df["Amount"].max(),
        len(df)
    ]
})

# Export everything to Excel
with pd.ExcelWriter(
    "../Excel/Expense_Tracker_Analysis.xlsx",
    engine="openpyxl"
) as writer:

    df.to_excel(
        writer, sheet_name="Expenses", index=False
    )

    category_summary.to_excel(
        writer, sheet_name="Category Summary", index=False
    )

    payment_summary.to_excel(
        writer, sheet_name="Payment Summary", index=False
    )

    daily_summary.to_excel(
        writer, sheet_name="Daily Summary", index=False
    )

    overall_summary.to_excel(
        writer, sheet_name="Overall Summary", index=False
    )

print("Excel report created successfully!")
print("Total records exported:", len(df))
