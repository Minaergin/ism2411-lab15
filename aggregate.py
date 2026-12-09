import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
print(df.head())

# Exercise 1: Revenue by Region
# Which region generated the most revenue?

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

print(region_revenue)

plt.bar(region_revenue["region"], region_revenue["revenue"], color="skyblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()
# The South generated the highest total revenue at $605,454.95.


# Exercise 2: Monthly Revenue Trend
# Which month generated the most revenue?

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()

print(monthly_revenue)

plt.figure()
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o", color="green")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
average_revenue = monthly_revenue.mean()

percent_above = (peak_revenue - average_revenue) / average_revenue * 100

print("Peak month:", peak_month)
print("Peak revenue:", peak_revenue)
print("Percentage above average:", round(percent_above, 2))

# December generated the highest revenue at $199,684.11,
# which was 26.48% above the average monthly revenue.

# Exercise 3: Order Size Distribution
# How are individual order values distributed?

plt.figure()
sns.histplot(data=df, x="revenue", bins=20, kde=True, color="purple")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print("Mean order size:", round(mean_order, 2))
print("Median order size:", round(median_order, 2))

# The distribution is right-skewed because larger orders
# increase the mean to $409.32, while the median is $144.99.
# The median is therefore a better representation of a typical order.

# Exercise 4: Average Order Value by Region
# Which region has the highest average order value?

average_order = df.groupby("region")["revenue"].mean().reset_index()
average_order = average_order.sort_values("revenue", ascending=False)

print(average_order)

# I chose a bar chart because it makes it easier to compare
# the average order values across different regions.

plt.figure()
plt.bar(average_order["region"], average_order["revenue"], color="pink")
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

# The North had the highest average order value at $454.00,
# despite the South generating the highest total revenue.

# Exercise 6: Multiple Aggregations

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)

region_summary["average_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]

print(region_summary)
# The South had the highest number of orders with 1,465 orders.
# The North had the highest average order value at $454.00.

#Reflection

#Question 1
# I think someone who has never seen this dataset could look at 
# my charts and find it relatively easy to understand the key finding
# because they all have labeled axes and descriptive titles.
#Theyre also sorted from highest to lowest to make the regions 
# easier to compare.

#Question 2 
# # Chart 1: The South generated the highest total revenue
# at $605,454.95, which was 28.61% above the regional average.

# Chart 2: December generated the highest monthly revenue
# at $199,684.11, which was 26.48% above the monthly average.

# Chart 3: The average order value was $409.32, and the
# median was $144.99. Which shows that larger orders increased
# the average, making the median a better representation
# of a typical order.

#Question 3
# The part I found a little difficult was determining which
# chart type to use for each question as well as interpreting 
# the results in a business context. WHile doing this lab I got a 
# better understanding of how to turn numerical data results to 
# meaningful insights that can be used to make business decisions.