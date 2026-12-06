
def calculate_total_income(transactions):
    total = 0

    for transaction in transactions:
        if transaction["type"].lower() == "income":
            total += float(transaction["amount"])

    return total


def calculate_total_expenses(transactions):
    total = 0

    for transaction in transactions:
        if transaction["type"].lower() == "expense":
            total += float(transaction["amount"])

    return total


def calculate_balance(transactions):
    income = calculate_total_income(transactions)
    expenses = calculate_total_expenses(transactions)

    return income - expenses


def check_budget_alerts(transactions, budgets):
    spending = {}

    for transaction in transactions:
        if transaction["type"].lower() == "expense":
            category = transaction["category"]
            amount = float(transaction["amount"])

            spending[category] = spending.get(category, 0) + amount

    alerts = []

    for category, budget in budgets.items():
        spent = spending.get(category, 0)

        if spent > budget:
            alerts.append(
                f"WARNING: {category} budget exceeded!"
            )

        elif spent == budget:
            alerts.append(
                f"ALERT: {category} budget fully used!"
            )

        else:
            remaining = budget - spent
            alerts.append(
                f"{category}: Rs.{remaining:.2f} remaining"
            )

    return alerts
