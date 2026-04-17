"""
export_for_powerbi.py
---------------------
Generates 5 clean analysis CSVs from the cleaned dataset.
Import each CSV into Power BI Desktop to build the dashboard.

Output files (in data/processed/):
  - monthly_sales.csv      → Sales Trends page
  - product_sales.csv      → Product Performance page
  - country_sales.csv      → Geographic Analysis page
  - customer_rfm.csv       → Customer Analytics page
  - hourly_trends.csv      → Operations/Heatmap page
"""

import os
import sys
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from clean_data import load_raw, clean, rfm_segmentation

PROCESSED_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "processed")


def export_monthly_sales(df):
    monthly = (
        df.groupby("YearMonth")
        .agg(
            Revenue=("Revenue", "sum"),
            Orders=("InvoiceNo", "nunique"),
            Customers=("CustomerID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .reset_index()
    )
    monthly["AOV"] = (monthly["Revenue"] / monthly["Orders"]).round(2)
    monthly["Revenue"] = monthly["Revenue"].round(2)
    path = os.path.join(PROCESSED_DIR, "monthly_sales.csv")
    monthly.to_csv(path, index=False)
    print(f"  ✅ monthly_sales.csv      ({len(monthly)} rows)")
    return monthly


def export_product_sales(df):
    products = (
        df.groupby(["StockCode", "Description"])
        .agg(
            Revenue=("Revenue", "sum"),
            Quantity=("Quantity", "sum"),
            Orders=("InvoiceNo", "nunique"),
        )
        .reset_index()
        .sort_values("Revenue", ascending=False)
    )
    products["Revenue"] = products["Revenue"].round(2)
    products["AvgOrderQty"] = (products["Quantity"] / products["Orders"]).round(1)
    path = os.path.join(PROCESSED_DIR, "product_sales.csv")
    products.to_csv(path, index=False)
    print(f"  ✅ product_sales.csv      ({len(products)} rows)")
    return products


def export_country_sales(df):
    country = (
        df.groupby("Country")
        .agg(
            Revenue=("Revenue", "sum"),
            Orders=("InvoiceNo", "nunique"),
            Customers=("CustomerID", "nunique"),
            Quantity=("Quantity", "sum"),
        )
        .reset_index()
        .sort_values("Revenue", ascending=False)
    )
    country["Revenue"] = country["Revenue"].round(2)
    country["Revenue_Pct"] = (country["Revenue"] / country["Revenue"].sum() * 100).round(2)
    path = os.path.join(PROCESSED_DIR, "country_sales.csv")
    country.to_csv(path, index=False)
    print(f"  ✅ country_sales.csv      ({len(country)} rows)")
    return country


def export_customer_rfm(rfm):
    rfm["Monetary"] = rfm["Monetary"].round(2)
    path = os.path.join(PROCESSED_DIR, "customer_rfm.csv")
    rfm.to_csv(path, index=False)
    print(f"  ✅ customer_rfm.csv       ({len(rfm)} rows)")
    return rfm


def export_hourly_trends(df):
    hourly = (
        df.groupby(["DayOfWeek", "Hour"])
        .agg(
            Revenue=("Revenue", "sum"),
            Orders=("InvoiceNo", "nunique"),
        )
        .reset_index()
    )
    # Add day order for correct sorting
    day_order = {"Monday": 1, "Tuesday": 2, "Wednesday": 3, "Thursday": 4,
                 "Friday": 5, "Saturday": 6, "Sunday": 7}
    hourly["DayOrder"] = hourly["DayOfWeek"].map(day_order)
    hourly["Revenue"] = hourly["Revenue"].round(2)
    path = os.path.join(PROCESSED_DIR, "hourly_trends.csv")
    hourly.to_csv(path, index=False)
    print(f"  ✅ hourly_trends.csv      ({len(hourly)} rows)")
    return hourly


def export_summary_kpis(df, rfm):
    total_revenue   = df["Revenue"].sum()
    total_orders    = df["InvoiceNo"].nunique()
    total_customers = df["CustomerID"].nunique()
    total_products  = df["StockCode"].nunique()
    avg_order_value = total_revenue / total_orders
    top_country     = df.groupby("Country")["Revenue"].sum().idxmax()

    kpis = pd.DataFrame({
        "KPI": ["Total Revenue (£)", "Total Orders", "Unique Customers",
                "Unique Products", "Avg Order Value (£)", "Top Country"],
        "Value": [
            f"£{total_revenue:,.0f}",
            f"{total_orders:,}",
            f"{total_customers:,}",
            f"{total_products:,}",
            f"£{avg_order_value:.2f}",
            top_country,
        ]
    })
    path = os.path.join(PROCESSED_DIR, "summary_kpis.csv")
    kpis.to_csv(path, index=False)
    print(f"  ✅ summary_kpis.csv       ({len(kpis)} KPIs)")
    print("\n  📊 Key Business Metrics:")
    for _, row in kpis.iterrows():
        print(f"     {row['KPI']:<25}: {row['Value']}")
    return kpis


def main():
    # Load and clean data
    df = load_raw()
    df = clean(df)
    rfm = rfm_segmentation(df)

    # Export
    os.makedirs(PROCESSED_DIR, exist_ok=True)
    print(f"\n📤 Exporting Power BI CSVs to: {os.path.abspath(PROCESSED_DIR)}\n")

    export_monthly_sales(df)
    export_product_sales(df)
    export_country_sales(df)
    export_customer_rfm(rfm)
    export_hourly_trends(df)
    export_summary_kpis(df, rfm)

    print("\n🎉 All exports complete! Ready to import into Power BI.")


if __name__ == "__main__":
    main()
