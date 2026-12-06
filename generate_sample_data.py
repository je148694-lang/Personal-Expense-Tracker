
import csv
import random
from datetime import date, timedelta
from storage import TRANSACTION_FILE, create_data_files

create_data_files()

categories = [
    "Food", "Travel", "Shopping",
    "Entertainment", "Education",
    "Healthcare", "Bills", "Salary", "Freelance"
]

descriptions = {
    "Food": ["Lunch", "Dinner", "Groceries", "Snacks"],
    "Travel": ["Fuel", "Bus fare", "Cab ride", "Train ticket"],
    "Shopping": ["Clothes", "Shoes", "Accessories"],
    "Entertainment": ["Movie", "Gaming", "Subscription"],
    "Education": ["Books", "Course fee", "Stationery"],
    "Healthcare": ["Medicine", "Doctor visit"],
    "Bills": ["Electricity bill", "Internet bill"],
    "Salary": ["Monthly salary"],
    "Freelance": ["Project payment", "Freelance work"]
}

rows = []
start_date = date(2026, 10, 1)

for i in range(1, 61):
    category = random.choice(categories)

    if category in ["Salary", "Freelance"]:
        transaction_type = "Income"
        amount = random.randint(3000, 30000)
    else:
        transaction_type = "Expense"
        amount = random.randint(100, 5000)

    transaction_date = start_date + timedelta(days=random.randint(0, 66))
    description = random.choice(descriptions[category])

    rows.append([
        i,
        transaction_type,
        amount,
        category,
        transaction_date,
        description
    ])

with open(TRANSACTION_FILE, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "transaction_id",
        "type",
        "amount",
        "category",
        "date",
        "description"
    ])

    writer.writerows(rows)

print("60 sample transactions generated successfully!")
