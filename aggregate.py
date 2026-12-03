# -- exercise 1 --

import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv("data/clean_sales.csv")

# Calculate total revenue by region
region_revenue = df.groupby("region")["revenue"].sum().reset_index()

# Sort revenue from highest to lowest
region_revenue = region_revenue.sort_values("revenue", ascending=False)

# Create bar chart
plt.bar(region_revenue["region"], region_revenue["revenue"], color="skyblue")

# Add title and labels
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

# Save chart
plt.savefig("charts/q1_revenue_by_region.png")

plt.show()

# State the top region and its dollar amount
print(region_revenue.iloc[0])



# -- exercise 2 --

# Convert order_date to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

# Extract month from order_date
df["month"] = df["order_date"].dt.month

# Calculate total revenue per month
monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()

# Create line chart
plt.plot(monthly_revenue["month"], monthly_revenue["revenue"], marker="o")

# Add title and labels
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")

# Show all 12 months on x-axis
plt.xticks(range(1, 13))

# Save chart
plt.savefig("charts/q2_monthly_trend.png")

plt.show()

# Calculate peak month and percentage above average
average_revenue = monthly_revenue["revenue"].mean()
peak_month = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]

print("Peak month:", peak_month["month"])
print("Peak revenue:", peak_month["revenue"])
print("Percentage above average:", ((peak_month["revenue"] - average_revenue) / average_revenue) * 100)


# -- exercise 3 --

# Create histogram of order revenue
plt.hist(df["revenue"], bins=20, color="skyblue", edgecolor="black")

# Add title and labels
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")

# Save chart
plt.savefig("charts/q3_order_distribution.png")

plt.show()

# Calculate median and mean order size
print("Median order size:", df["revenue"].median())
print("Mean order size:", df["revenue"].mean())


# -- exercise 4 --

# Create day of the week column
df["day_of_week"] = df["order_date"].dt.day_name()

# Calculate total revenue by day of the week
weekday_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

weekday_revenue = df.groupby("day_of_week")["revenue"].sum().reindex(weekday_order).reset_index()

# A bar chart makes it easy to compare revenue across the days of the week.
plt.bar(weekday_revenue["day_of_week"], weekday_revenue["revenue"], color="lightgreen")

# Add title and labels
plt.title("Total Revenue by Day of the Week")
plt.xlabel("Day of the Week")
plt.ylabel("Total Revenue ($)")

# Rotate labels for readability
plt.xticks(rotation=45)

# Save chart
plt.savefig("charts/q4_custom.png", bbox_inches="tight")

plt.show()

# Print the day with the highest revenue
print("Highest revenue day:")
print(weekday_revenue.loc[weekday_revenue["revenue"].idxmax()])


# -- exercise 5 --

# Recreate Q1 using Seaborn
sns.barplot(data=region_revenue, x="region", y="revenue", color="skyblue")

# Add title and labels
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

# Save Seaborn chart
plt.savefig("charts/q1_revenue_by_region.png")

plt.show()

# Seaborn provides a simpler way to create attractive charts with less formatting code.


# -- exercise 6 --

# Calculate total revenue and order count by region
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()

# Calculate average order value
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

# Print resulting DataFrame
print(region_summary)

# Identify region with the most orders
most_orders = region_summary.loc[region_summary["order_count"].idxmax()]

# Identify region with the highest average order value
highest_average = region_summary.loc[region_summary["average_order_value"].idxmax()]

print("Region with the most orders:", most_orders["region"])
print("Region with the highest average order value:", highest_average["region"])

# The region names and values above identify which region leads in order count and average order value.


# -- self assessment --

# 1. The charts use appropriate chart types, titles, and labels to make the business findings easier to understand.
# 2. The charts show revenue by region, monthly revenue trends, and order size distribution. Specific numbers and percentages are included in the findings.
# 3. The most difficult part was understanding how to group and aggregate the data and create charts. I also needed to understand how to save the charts correctly.


print(df.columns.tolist())
