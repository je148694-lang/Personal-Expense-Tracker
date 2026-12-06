
import csv
from storage import create_data_files, TRANSACTION_FILE, save_budgets

create_data_files()

# Sample transactions for testing
sample_transactions = [
    [1, "Income", 25000, "Salary", "2026-12-01", "Monthly salary"],
    [2, "Expense", 500, "Food", "2026-12-02", "Lunch"],
    [3, "Expense", 1200, "Travel", "2026-12-03", "Fuel"],
    [4, "Expense", 2500, "Shopping", "2026-12-04", "Clothes"],
    [5, "Income", 5000, "Freelance", "2026-12-05", "Project payment"],
    [6, "Expense", 800, "Food", "2026-12-06", "Dinner"],
    [7, "Expense", 600, "Entertainment", "2026-12-06", "Movie"]
]

# Write sample records into CSV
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

    writer.writerows(sample_transactions)

# Save budgets
budgets = {
    "Food": 3000,
    "Travel": 2000,
    "Shopping": 3000,
    "Entertainment": 1500
}

save_budgets(budgets)

print("Sample transactions created successfully!")
print("Total records:", len(sample_transactions))
