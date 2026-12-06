
from storage import load_transactions, load_budgets
from budget import (
    calculate_total_income,
    calculate_total_expenses,
    calculate_balance,
    check_budget_alerts
)

# Load saved data
transactions = load_transactions()
budgets = load_budgets()

# Calculate financial summary
income = calculate_total_income(transactions)
expenses = calculate_total_expenses(transactions)
balance = calculate_balance(transactions)

print("===== FINANCIAL SUMMARY =====")
print(f"Total Income: Rs.{income:.2f}")
print(f"Total Expenses: Rs.{expenses:.2f}")
print(f"Remaining Balance: Rs.{balance:.2f}")

# Display budget alerts
print("\n===== BUDGET ADVISOR =====")

alerts = check_budget_alerts(transactions, budgets)

for alert in alerts:
    print(alert)
