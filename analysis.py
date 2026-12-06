
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

from storage import TRANSACTION_FILE


def load_and_clean_data():
    df = pd.read_csv(TRANSACTION_FILE)

    # Remove duplicate records
    df = df.drop_duplicates()

    # Handle missing values
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df["amount"] = df["amount"].fillna(0)

    df["category"] = df["category"].fillna("Uncategorized")
    df["type"] = df["type"].fillna("Unknown")

    # Convert dates
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    return df


def calculate_statistics(df):
    expenses = df[df["type"].str.lower() == "expense"]["amount"]

    if len(expenses) == 0:
        return {
            "mean": 0,
            "maximum": 0,
            "minimum": 0,
            "standard_deviation": 0
        }

    return {
        "mean": np.mean(expenses),
        "maximum": np.max(expenses),
        "minimum": np.min(expenses),
        "standard_deviation": np.std(expenses)
    }


def category_analysis(df):
    expenses = df[df["type"].str.lower() == "expense"]

    return expenses.groupby("category")["amount"].sum()


def generate_charts(df):
    os.makedirs("charts", exist_ok=True)

    expenses = df[df["type"].str.lower() == "expense"]

    # Chart 1: Category-wise spending
    category_totals = expenses.groupby("category")["amount"].sum()

    plt.figure(figsize=(8, 5))
    category_totals.plot(kind="bar")
    plt.title("Category-wise Expenses")
    plt.xlabel("Category")
    plt.ylabel("Amount (Rs.)")
    plt.tight_layout()
    plt.savefig("charts/category_expenses.png")
    plt.close()

    # Chart 2: Income vs Expenses
    totals = df.groupby("type")["amount"].sum()

    plt.figure(figsize=(7, 5))
    totals.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Income vs Expenses")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("charts/income_vs_expenses.png")
    plt.close()

    # Chart 3: Expense distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(expenses["amount"], bins=10, kde=True)
    plt.title("Expense Distribution")
    plt.xlabel("Expense Amount (Rs.)")
    plt.tight_layout()
    plt.savefig("charts/expense_distribution.png")
    plt.close()

    print("Three charts generated successfully!")


def generate_insights(df, stats):
    os.makedirs("reports", exist_ok=True)

    category_totals = category_analysis(df)

    with open("reports/insights.txt", "w") as file:
        file.write("PERSONAL EXPENSE ANALYSIS\n")
        file.write("=========================\n\n")

        file.write(f"Average Expense: Rs.{stats['mean']:.2f}\n")
        file.write(f"Highest Expense: Rs.{stats['maximum']:.2f}\n")
        file.write(f"Lowest Expense: Rs.{stats['minimum']:.2f}\n")
        file.write(
            f"Standard Deviation: Rs.{stats['standard_deviation']:.2f}\n"
        )

        file.write("\nCATEGORY-WISE SPENDING\n")

        for category, amount in category_totals.items():
            file.write(f"{category}: Rs.{amount:.2f}\n")

    print("Insights saved successfully!")
