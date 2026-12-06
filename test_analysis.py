
from analysis import (
    load_and_clean_data,
    calculate_statistics,
    category_analysis,
    generate_charts,
    generate_insights
)

# Load and clean transaction data
df = load_and_clean_data()

print("===== CLEANED TRANSACTION DATA =====")
print(df)

# Calculate statistics
stats = calculate_statistics(df)

print("\n===== EXPENSE STATISTICS =====")
for key, value in stats.items():
    print(f"{key}: Rs.{value:.2f}")

# Category analysis
print("\n===== CATEGORY-WISE SPENDING =====")
print(category_analysis(df))

# Generate charts
generate_charts(df)

# Generate insights report
generate_insights(df, stats)
