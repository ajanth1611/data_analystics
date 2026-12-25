import pandas as pd
from pathlib import Path

df = pd.read_csv(Path(__file__).resolve().with_name("olist_full_dataset.csv"))
print(df.head(5))
print(df.info())
print(df.shape)
print(df.isnull().sum())
print(df.groupby("order_status")["order_approved_at"].apply(lambda x : x.isnull().sum()))
print(df[["order_purchase_timestamp","order_approved_at"]].isnull().sum())
orders_approved_missing = df[df["order_approved_at"].isnull()]
print(orders_approved_missing[["order_id","order_status","order_purchase_timestamp"]])
df["approval_date_missing"] = (
    df["order_approved_at"].isnull()
).astype(int)
print(df["approval_date_missing"].value_counts())
df["order_approved_at"] = df["order_approved_at"].fillna(
    df["order_purchase_timestamp"]
)
print(df["order_approved_at"].isnull().sum())
print(df[["order_id","order_status","order_purchase_timestamp","order_approved_at"]])
df["review_id"] = df["review_id"].fillna("no review") # avoid missing values in review_id column
avg_review_score = df["review_score"].mean() # check the mean of review_score column
df["review_score"] = df["review_score"].fillna(avg_review_score) # fill missing values in review_score column with the mean
df["order_delivered_carrier_date"] = df["order_delivered_carrier_date"].fillna("NAT") # fill missing values in order_delivered_carrier_date column with order_delivered_customer_date
df["order_delivered_customer_date"] = df["order_delivered_customer_date"].fillna("NAT") # fill missing values in order_delivered_customer_date column with order_delivered_carrier_date
df["payment_sequential"] = df["payment_sequential"].fillna(df["payment_sequential"].mean()) # fill missing values in payment_sequential column with the mean
df["payment_type"] = df["payment_type"].fillna("unknown") # fill missing values in payment_type column with "unknown"
df["payment_installments"] = df["payment_installments"].fillna(df["payment_installments"].mean()) # fill missing values in payment_installments column with the mean
df["payment_value"] = df["payment_value"].fillna(df["payment_value"].mean()) # fill missing values in payment_value column with the mean
df["product_category_name_english"] = df["product_category_name_english"].fillna(
    "unknown"
)
df["product_category_name"] = df["product_category_name"].fillna("unknown")
df = df.drop(columns=["product_category_name_english"]) # drop product_category_name_english column
print(df.isnull().sum())
exact_duplicate_count = df.duplicated().sum()
print(f"Exact duplicate rows: {exact_duplicate_count}")

if exact_duplicate_count:
    df = df.drop_duplicates()
    print(f"Rows after removing exact duplicates: {len(df)}")

print(f"Repeated order_id rows: {df.duplicated(subset=['order_id'], keep=False).sum()}")
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]
for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")

df["total_item_value"] = df["price"] + df["freight_value"]
df["approval_time"] = (
    df["order_approved_at"] - df["order_purchase_timestamp"]
).dt.total_seconds() / 3600
df["delivery_time"] = (
    df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
).dt.total_seconds() / 86400
df["estimation_time_of_delivery"] = (
    df["order_estimated_delivery_date"] - df["order_purchase_timestamp"]
).dt.total_seconds() / 86400
df["delay_in_delivery"] = (
    df["order_delivered_customer_date"] - df["order_estimated_delivery_date"]
).dt.total_seconds() / 86400
df["purchase_year"] = df["order_purchase_timestamp"].dt.year
df["purchase_month"] = df["order_purchase_timestamp"].dt.month
df["purchase_day"] = df["order_purchase_timestamp"].dt.day
df["purchase_hour"] = df["order_purchase_timestamp"].dt.hour
df["purchase_weekday"] = df["order_purchase_timestamp"].dt.day_name()
new_features = [
    "total_item_value",
    "approval_time",
    "delivery_time",
    "estimation_time_of_delivery",
    "delay_in_delivery",
    "purchase_year",
    "purchase_month",
    "purchase_day",
    "purchase_hour",
    "purchase_weekday"
]
df["order_delivered_carrier_date"] = df["order_delivered_carrier_date"].fillna("NA")
df["order_delivered_customer_date"] = df["order_delivered_customer_date"].fillna("NA")
df["delivery_time"] = df["delivery_time"].fillna("NA")
df["delay_in_delivery"] = df["delay_in_delivery"].fillna("NA")
print(df[new_features].head(5))
print(df.info())
print(df.shape)
df.to_csv(Path(__file__).resolve().with_name("olist_cleaned_data.csv"), index=False)