
import csv
import json
import os

DATA_FOLDER = "data"

TRANSACTION_FILE = os.path.join(DATA_FOLDER, "transactions.csv")
BUDGET_FILE = os.path.join(DATA_FOLDER, "budgets.json")


def create_data_files():
    os.makedirs(DATA_FOLDER, exist_ok=True)

    if not os.path.exists(TRANSACTION_FILE):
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

    if not os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE, "w") as file:
            json.dump({}, file, indent=4)


def save_transaction(transaction, transaction_type):
    create_data_files()

    with open(TRANSACTION_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            transaction.transaction_id,
            transaction_type,
            transaction.amount,
            transaction.category,
            transaction.date,
            transaction.description
        ])


def load_transactions():
    create_data_files()

    transactions = []

    with open(TRANSACTION_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            transactions.append(row)

    return transactions


def save_budgets(budgets):
    create_data_files()

    with open(BUDGET_FILE, "w") as file:
        json.dump(budgets, file, indent=4)


def load_budgets():
    create_data_files()

    with open(BUDGET_FILE, "r") as file:
        return json.load(file)
