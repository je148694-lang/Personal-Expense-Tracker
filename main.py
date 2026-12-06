
from models import Expense, Income
from storage import (
    save_transaction,
    load_transactions,
    load_budgets,
    save_budgets
)
from budget import (
    calculate_total_income,
    calculate_total_expenses,
    calculate_balance,
    check_budget_alerts
)
from analysis import (
    load_and_clean_data,
    calculate_statistics,
    category_analysis,
    generate_charts,
    generate_insights
)

from datetime import date
TRANSACTION_TYPES = ("Income", "Expense")

# Generate a unique transaction ID
def generate_transaction_id():
    transactions = load_transactions()

    if len(transactions) == 0:
        return 1

    ids = [int(transaction["transaction_id"]) for transaction in transactions]

    return max(ids) + 1

def recursive_total_expenses(transactions, index=0):
    if index == len(transactions):
        return 0

    transaction = transactions[index]

    if transaction["type"].lower() == "expense":
        amount = float(transaction["amount"])
    else:
        amount = 0

    return amount + recursive_total_expenses(transactions, index + 1)

def analyze_categories():
    transactions = load_transactions()

    # List comprehension
    expense_categories = [
        transaction["category"].strip().title()
        for transaction in transactions
        if transaction["type"].lower() == "expense"
    ]

    # Set: get unique categories
    unique_categories = set(expense_categories)
        # Dictionary: count category frequency
    category_frequency = {}

    for category in expense_categories:
        category_frequency[category] = (
            category_frequency.get(category, 0) + 1
        )

    print("\nCategory Frequency:")
    for category, count in category_frequency.items():
        print(f"{category}: {count} transactions")
    print("\n--- CATEGORY ANALYSIS ---")
    print("All Expense Categories:", expense_categories)
    print("Unique Categories:", unique_categories)
    print("Total Unique Categories:", len(unique_categories))


def sort_transactions():
    transactions = load_transactions()

    sorted_transactions = sorted(
        transactions,
        key=lambda transaction: float(transaction["amount"]),
        reverse=True
    )

    print("\n--- TRANSACTIONS SORTED BY AMOUNT ---")

    for transaction in sorted_transactions:
        print(
            f"{transaction['type']} | "
            f"Rs.{float(transaction['amount']):.2f} | "
            f"{transaction['category']}"
        )
    
# Custom exception
class InvalidTransactionError(Exception):
    pass


# Add income or expense
def add_transaction():
    print("\n--- ADD TRANSACTION ---")

    print("1. Income")
    print("2. Expense")

    choice = input("Choose transaction type: ")

    if choice == "1":
        transaction_type = TRANSACTION_TYPES[0]
    elif choice == "2":
        transaction_type = TRANSACTION_TYPES[1]
    else:
        print("Invalid choice!")
        return

    try:
        amount = float(input("Enter amount (Rs.): "))

        if amount <= 0:
            raise InvalidTransactionError(
                "Amount must be greater than zero."
            )

        category = input("Enter category: ").strip()

        if not category:
            raise InvalidTransactionError(
                "Category cannot be empty."
            )

        description = input("Enter description: ").strip()

        transaction_id = generate_transaction_id()
        transaction_date = str(date.today())

        if transaction_type == "Income":
            transaction = Income(
                transaction_id,
                amount,
                category,
                transaction_date,
                description
            )
        else:
            transaction = Expense(
                transaction_id,
                amount,
                category,
                transaction_date,
                description
            )

        save_transaction(transaction, transaction_type)

        print("\nTransaction added successfully!")

    except ValueError:
        print("Please enter a valid numeric amount.")

    except InvalidTransactionError as error:
        print("Error:", error)


# View all transactions
def view_transactions():
    print("\n--- ALL TRANSACTIONS ---")

    transactions = load_transactions()

    if not transactions:
        print("No transactions found.")
        return

    for transaction in transactions:
        print(
            f"ID: {transaction['transaction_id']} | "
            f"Type: {transaction['type']} | "
            f"Amount: Rs.{float(transaction['amount']):.2f} | "
            f"Category: {transaction['category']} | "
            f"Date: {transaction['date']} | "
            f"Description: {transaction['description']}"
        )


# Show income, expenses and balance
def show_balance():
    print("\n--- ACCOUNT SUMMARY ---")

    transactions = load_transactions()

    income = calculate_total_income(transactions)
    expenses = calculate_total_expenses(transactions)
    balance = calculate_balance(transactions)

    print(f"Total Income: Rs.{income:.2f}")
    print(f"Total Expenses: Rs.{expenses:.2f}")
    print(f"Current Balance: Rs.{balance:.2f}")

    recursive_expenses = recursive_total_expenses(transactions)
    print(f"Recursive Expense Calculation: Rs.{recursive_expenses:.2f}")


# Show budget status
def show_budget_status():
    print("\n--- BUDGET ADVISOR ---")

    transactions = load_transactions()
    budgets = load_budgets()

    if not budgets:
        print("No budgets have been set yet.")
        return

    alerts = check_budget_alerts(transactions, budgets)

    for alert in alerts:
        print(alert)


# Set or update a category budget
def set_category_budget():
    print("\n--- SET CATEGORY BUDGET ---")

    budgets = load_budgets()

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    try:
        amount = float(input("Enter budget amount (Rs.): "))

        if amount <= 0:
            print("Budget must be greater than zero.")
            return

        budgets[category] = amount
        save_budgets(budgets)

        print(
            f"Budget for {category} set to Rs.{amount:.2f}"
        )

    except ValueError:
        print("Please enter a valid numeric amount.")


# Display expense analysis and generate charts
def show_analysis():
    print("\n--- EXPENSE ANALYSIS ---")

    try:
        df = load_and_clean_data()

        if df.empty:
            print("No transaction data available.")
            return

        stats = calculate_statistics(df)
        categories = category_analysis(df)

        print("\nExpense Statistics:")
        print(f"Average: Rs.{stats['mean']:.2f}")
        print(f"Maximum: Rs.{stats['maximum']:.2f}")
        print(f"Minimum: Rs.{stats['minimum']:.2f}")
        print(
            f"Standard Deviation: "
            f"Rs.{stats['standard_deviation']:.2f}"
        )

        print("\nCategory-wise Spending:")
        print(categories)

        generate_charts(df)
        generate_insights(df, stats)

    except Exception as error:
        print("Analysis error:", error)


# Main application menu
def main():
    while True:
        print("\n================================")
        print("   PERSONAL EXPENSE TRACKER")
        print("================================")

        print("1. Add Income or Expense")
        print("2. View All Transactions")
        print("3. View Account Balance")
        print("4. Set Category Budget")
        print("5. View Budget Status")
        print("6. Expense Analysis")
        print("7. Exit")
        print("8. Category Analysis")
        print("9. Sort Transactions by Amount")
        choice = input("\nEnter your choice (1-9): ")

        if choice == "1":
            add_transaction()

        elif choice == "2":
            view_transactions()

        elif choice == "3":
            show_balance()

        elif choice == "4":
            set_category_budget()

        elif choice == "5":
            show_budget_status()

        elif choice == "6":
            show_analysis()

        elif choice == "7":
            print("Thank you for using Personal Expense Tracker!")
            break

        elif choice == "8":
            analyze_categories()

        elif choice == "9":
          sort_transactions()

        else:
            print("Invalid choice! Please select 1-9.")


# Program entry point
if __name__ == "__main__":
    main()
