
# Personal Expense Tracker & Budget Advisor

## Project Overview
The Personal Expense Tracker & Budget Advisor is a Python-based application designed to help users manage their income, expenses, and budgets. It provides transaction management, budget alerts, financial summaries, and graphical expense analysis.

## Features
- Add income and expense transactions.
- View all saved transactions.
- Calculate total income, expenses, and balance.
- Set category-wise budgets.
- Receive budget alerts.
- Sort transactions by amount using lambda.
- Analyze category frequency.
- Calculate expenses recursively.
- Store transactions in CSV and budgets in JSON.
- Clean and analyze data using Pandas.
- Calculate statistics using NumPy.
- Generate visual reports using Matplotlib and Seaborn.

## Technologies Used
- Python 3
- Pandas
- NumPy
- Matplotlib
- Seaborn
- CSV
- JSON

## Project Structure
```text
PersonalExpenseTracker/
├── main.py
├── models.py
├── storage.py
├── budget.py
├── analysis.py
├── generate_sample_data.py
├── data/
├── charts/
├── reports/
├── screenshots/
├── README.md
└── requirements.txt
```

## Installation and Setup

1. Clone the repository:
   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Open the project folder:
   ```bash
   cd PersonalExpenseTracker
   ```

3. Install dependencies:
   ```bash
   pip install pandas numpy matplotlib seaborn
   ```

4. Run the application:
   ```bash
   python main.py
   ```

## Sample Dataset
The project includes 60 sample transactions containing income and expenses across multiple categories.

To regenerate the dataset:
```bash
python generate_sample_data.py
```

**Note:** Running the generator replaces the existing transaction CSV with new sample data.

## Data Analysis
The application generates three charts:
1. Category-wise Expenses
2. Income vs Expenses
3. Expense Distribution

It also creates a financial insights report at `reports/insights.txt`.

## Python Concepts Demonstrated
- Conditional statements and loops
- Functions and recursion
- Lists, tuples, sets, and dictionaries
- List comprehension
- Lambda functions
- Object-oriented programming
- Encapsulation, inheritance, and polymorphism
- Exception handling
- File handling
- Data analysis and visualization

## Author
Sparsh Suri

B.Tech Computer Science and Engineering
