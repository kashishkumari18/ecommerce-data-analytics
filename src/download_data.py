"""
download_data.py
----------------
Downloads the UCI Online Retail II dataset (real UK e-commerce data 2009-2011)
directly from UCI archive as a zip, extracts the Excel, converts to CSV.
"""

import os
import sys
import urllib.request
import zipfile
import pandas as pd

# Fix Windows console encoding
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE_DIR      = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR       = os.path.join(BASE_DIR, "data", "raw")
ZIP_PATH      = os.path.join(RAW_DIR, "online_retail_ii.zip")
EXCEL_PATH    = os.path.join(RAW_DIR, "online_retail_II.xlsx")
CSV_PATH      = os.path.join(RAW_DIR, "online_retail_ii.csv")
DATASET_URL   = "https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip"


def download_data():
    os.makedirs(RAW_DIR, exist_ok=True)

    # Download zip if not already present
    if not os.path.exists(EXCEL_PATH) and not os.path.exists(CSV_PATH):
        print("[INFO] Downloading Online Retail II dataset from UCI Repository...")
        print("       (~43 MB, real UK e-commerce data 2009-2011)")
        urllib.request.urlretrieve(DATASET_URL, ZIP_PATH)
        print("[OK]   Download complete.")

        print("[INFO] Extracting...")
        with zipfile.ZipFile(ZIP_PATH, "r") as z:
            z.extractall(RAW_DIR)
        os.remove(ZIP_PATH)
        print("[OK]   Extracted: online_retail_II.xlsx")
    elif os.path.exists(EXCEL_PATH):
        print("[INFO] Excel file already exists, converting to CSV...")
    elif os.path.exists(CSV_PATH):
        print("[INFO] CSV already exists, loading...")
        df = pd.read_csv(CSV_PATH)
        print(f"[OK]   Loaded {len(df):,} rows from existing CSV.")
        return df

    # Convert Excel -> CSV (both sheets combined)
    print("[INFO] Reading Excel file (may take 30-60 seconds for 1M rows)...")
    df_2009 = pd.read_excel(EXCEL_PATH, sheet_name="Year 2009-2010", dtype={"Customer ID": str})
    df_2010 = pd.read_excel(EXCEL_PATH, sheet_name="Year 2010-2011", dtype={"Customer ID": str})
    df = pd.concat([df_2009, df_2010], ignore_index=True)

    print(f"[OK]   Combined dataset: {len(df):,} rows")
    print(f"       Columns: {list(df.columns)}")

    df.to_csv(CSV_PATH, index=False)
    print(f"[SAVED] {CSV_PATH}")
    return df


if __name__ == "__main__":
    download_data()
