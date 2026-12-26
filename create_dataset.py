
import pandas as pd

# Create 30 expense records
data = {
    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10", "2026-12-11", "2026-12-12",
        "2026-12-13", "2026-12-14", "2026-12-15",
        "2026-12-16", "2026-12-17", "2026-12-18",
        "2026-12-19", "2026-12-20", "2026-12-21",
        "2026-12-22", "2026-12-23", "2026-12-24",
        "2026-12-25", "2026-12-26", "2026-12-27",
        "2026-12-28", "2026-12-29", "2026-12-30"
    ],

    "Category": [
        "Food", "Transport", "Shopping", "Education",
        "Food", "Entertainment", "Transport", "Food",
        "Shopping", "Bills", "Education", "Food",
        "Transport", "Entertainment", "Shopping",
        "Food", "Bills", "Education", "Transport",
        "Food", "Shopping", "Entertainment", "Bills",
        "Food", "Education", "Transport", "Shopping",
        "Food", "Bills", "Entertainment"
    ],

    "Description": [
        "Breakfast", "Bus", "Shirt", "Books", "Lunch",
        "Movie", "Auto", "Dinner", "Shoes", "Electricity",
        "Notebook", "Snacks", "Petrol", "Game", "Bag",
        "Breakfast", "Mobile Recharge", "Course Fee",
        "Bus", "Lunch", "Watch", "Movie Ticket",
        "Internet Bill", "Dinner", "Pen Set", "Petrol",
        "T-shirt", "Snacks", "Water Bill", "Music"
    ],

    "Amount": [
        80, 50, 750, 450, 120, 250, 100, 180, 1200, 900,
        150, 60, 300, 200, 650, 90, 399, 500, 50, 140,
        850, 300, 600, 160, 100, 250, 550, 70, 200, 150
    ],

    "Payment_Method": [
        "UPI", "Cash", "UPI", "Cash", "UPI",
        "UPI", "Cash", "UPI", "Card", "UPI",
        "Cash", "UPI", "Cash", "UPI", "Card",
        "Cash", "UPI", "UPI", "Cash", "UPI",
        "Card", "UPI", "UPI", "Cash", "UPI",
        "Cash", "Card", "UPI", "Cash", "UPI"
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Save dataset as CSV
df.to_csv("../Dataset/expense_data.csv", index=False)

print("Expense dataset created successfully!")
print("Total records:", len(df))
print(df.head(10))
