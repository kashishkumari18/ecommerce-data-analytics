"""
clean_data.py
-------------
Cleans the raw UCI Online Retail II dataset and engineers new features:
  - Removes cancelled orders, nulls, bad rows
  - Adds Revenue, temporal features, RFM customer segmentation
Saves cleaned data to data/raw/online_retail_cleaned.csv
"""

import os
import pandas as pd
import numpy as np

RAW_PATH     = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "online_retail_ii.csv")
CLEANED_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "online_retail_cleaned.csv")


def load_raw():
    print("📂 Loading raw data...")
    df = pd.read_csv(RAW_PATH, dtype={"CustomerID": str})
    print(f"   Raw rows: {len(df):,}")
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    print("\n🧹 Cleaning data...")

    # 1. Remove cancellations (InvoiceNo starts with 'C')
    cancelled_mask = df["Invoice"].astype(str).str.startswith("C")
    df = df[~cancelled_mask]
    print(f"   After removing cancellations : {len(df):,}")

    # 2. Drop rows with missing CustomerID or Description
    df = df.dropna(subset=["Customer ID", "Description"])
    print(f"   After dropping missing IDs   : {len(df):,}")

    # 3. Remove rows with Quantity <= 0 or Price <= 0
    df = df[(df["Quantity"] > 0) & (df["Price"] > 0)]
    print(f"   After removing bad quantities: {len(df):,}")

    # 4. Rename columns for clarity
    df = df.rename(columns={
        "Invoice":     "InvoiceNo",
        "StockCode":   "StockCode",
        "Description": "Description",
        "Quantity":    "Quantity",
        "InvoiceDate": "InvoiceDate",
        "Price":       "UnitPrice",
        "Customer ID": "CustomerID",
        "Country":     "Country",
    })

    # 5. Parse InvoiceDate
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    # 6. Feature Engineering — Time
    df["Year"]       = df["InvoiceDate"].dt.year
    df["Month"]      = df["InvoiceDate"].dt.month
    df["MonthName"]  = df["InvoiceDate"].dt.strftime("%b")
    df["YearMonth"]  = df["InvoiceDate"].dt.to_period("M").astype(str)
    df["DayOfWeek"]  = df["InvoiceDate"].dt.day_name()
    df["Hour"]       = df["InvoiceDate"].dt.hour

    # 7. Feature Engineering — Revenue
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    print(f"\n✅ Cleaned rows: {len(df):,}")
    return df


def rfm_segmentation(df: pd.DataFrame) -> pd.DataFrame:
    """Compute RFM scores and assign customer segments."""
    print("\n📊 Computing RFM segmentation...")

    snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

    rfm = df.groupby("CustomerID").agg(
        Recency=("InvoiceDate",  lambda x: (snapshot_date - x.max()).days),
        Frequency=("InvoiceNo",  "nunique"),
        Monetary=("Revenue",     "sum")
    ).reset_index()

    # Score each dimension 1–4 (higher = better)
    rfm["R_Score"] = pd.qcut(rfm["Recency"],   4, labels=[4, 3, 2, 1]).astype(int)
    rfm["F_Score"] = pd.qcut(rfm["Frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)
    rfm["M_Score"] = pd.qcut(rfm["Monetary"].rank(method="first"),  4, labels=[1, 2, 3, 4]).astype(int)
    rfm["RFM_Score"] = rfm["R_Score"] + rfm["F_Score"] + rfm["M_Score"]

    # Segment labels
    def segment(score):
        if score >= 10: return "Champions"
        elif score >= 8: return "Loyal Customers"
        elif score >= 6: return "Potential Loyalists"
        elif score >= 4: return "At Risk"
        else:            return "Lost"

    rfm["Segment"] = rfm["RFM_Score"].apply(segment)

    counts = rfm["Segment"].value_counts()
    print("   Segments:")
    for seg, count in counts.items():
        print(f"     {seg:<22}: {count:,} customers")

    return rfm


def main():
    df = load_raw()
    df = clean(df)
    rfm = rfm_segmentation(df)

    # Save cleaned transaction data
    os.makedirs(os.path.dirname(CLEANED_PATH), exist_ok=True)
    df.to_csv(CLEANED_PATH, index=False)
    print(f"\n💾 Cleaned data saved to : {os.path.abspath(CLEANED_PATH)}")

    # Save RFM data
    rfm_path = CLEANED_PATH.replace("online_retail_cleaned.csv", "rfm_data.csv")
    rfm.to_csv(rfm_path, index=False)
    print(f"💾 RFM data saved to     : {os.path.abspath(rfm_path)}")

    return df, rfm


if __name__ == "__main__":
    main()
