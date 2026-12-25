import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

df = pd.read_csv(Path(__file__).resolve().with_name("olist_cleaned_data.csv"))
print(df.head(5))
print(df.isnull().sum())

# plt.figure(figsize=(10, 6))
# sns.regplot(
#     data=df,
#     x='price',
#     y='freight_value',
#     scatter_kws={'alpha': 0.4},
#     line_kws={'color': 'red'}
# )

# plt.title("Regression: Product Price vs Freight Value")
# plt.xlabel("Product Price")
# plt.ylabel("Freight Value")

# plt.show()
# plt.figure(figsize=(10,6))
# sns.boxplot(
#     data=df,
#     x='order_status',
#     y='delivery_time'
# )

# plt.title("Delivery Time by Order Status")
# plt.xticks(rotation=45)
# plt.show()
# numeric_fun = df.select_dtypes(include=['int64', 'float64'])
# correlation = numeric_fun.corr()
# plt.figure(figsize=(13,8))
# sns.heatmap(
#     correlation,
#     annot=True,
#     cmap='coolwarm',
#     fmt='.2f',
#     linewidths= 0.5
# )
# plt.title("correlation map")
# plt.show()
# category_counts = df['product_category_name'].value_counts().head(8)

# plt.figure(figsize=(8, 8))
# plt.pie(
#     category_counts,
#     labels=category_counts.index,
#     autopct='%1.1f%%'
# )
# plt.title("Top 8 Product Categories")
# plt.show()
# plt.figure(figsize=(10, 6))
# top_categories = df["product_category_name"].value_counts().head(8).index
# category_scores = (
#     df[df["product_category_name"].isin(top_categories)]
#     .groupby("product_category_name", as_index=False)["review_score"]
#     .mean()
# )
# sns.barplot(
#     data=category_scores,
#     x="review_score",
#     y="product_category_name",
# )
# plt.xlabel("Average review score")
# plt.ylabel("Product category")
# plt.title("Average Score of Top Product Categories")
# plt.show()
# payment = df["payment_type"].value_counts()
# plt.figure(figsize=(10, 6))
# plt.pie(
#     payment.values,
#     labels=payment.index,
#     autopct='%1.1f%%'
# )
# plt.title("Most Used Payment Methods")
# plt.show()
# plt.figure(figsize=(10,6))
# sns.barplot(
#     data = df,
#     x = 'review_score',
#     y='delivery_time'
# )
# plt.title("the score of the delivery time")
# plt.xlabel("review score")
# plt.ylabel("delivery time")
# plt.show()
# product_sales = (
#     df.groupby("product_category_name")["order_id"]
#     .count()
#     .rename("order_count")
#     .reset_index()
    
# )
# print(product_sales)
# plt.figure(figsize=(12, 8))
# sns.barplot(
#     data = product_sales.head(8),
#     x='order_count',
#     y='product_category_name'
# )
# plt.xlabel("Number of Orders")
# plt.ylabel("Product Category")
# plt.title("Sales Count by Product Category")
# plt.tight_layout()
# plt.show()
# sales_performance= (
#     df.groupby("purchase_year")["order_id"].count().rename("sales_year").reset_index()

# )
# print(sales_performance)
# plt.figure(figsize=(10,6))
# sns.barplot(
#     data = sales_performance,
#     x = 'sales_year',
#     y= 'purchase_year'

# )
# plt.xlabel("sales year")
# plt.ylabel("purchase year")
# plt.title("sales over an year")
# plt.show()