# 📦 E-Commerce Sales Analytics

> **Real-data** end-to-end analytics project using 1M+ transactions from a UK-based online retailer (2009–2011).  
> Features a Python data pipeline, an interactive web dashboard, and a full Power BI setup guide.

---

## 📊 Dashboard Preview

Run the dashboard locally:
```bash
python dashboard/app.py
```
Then open → **http://localhost:8050**

---

## 🗃️ Dataset

| Property | Details |
|----------|---------|
| Source | [UCI Machine Learning Repository — Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) |
| License | CC BY 4.0 (open, free to use) |
| Records | 1,067,371 real transactions |
| Period | Dec 2009 – Dec 2011 |
| Region | UK-based non-store online retailer |
| Fields | InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country |

---

## 🏗️ Project Structure

```
ecommerce-analytics/
├── data/
│   ├── raw/                    # Downloaded raw data
│   └── processed/              # Cleaned CSVs for Power BI & dashboard
├── src/
│   ├── download_data.py        # Auto-download dataset from UCI
│   ├── clean_data.py           # Data cleaning + RFM segmentation
│   └── export_for_powerbi.py   # Export 6 analysis-ready CSVs
├── dashboard/
│   └── app.py                  # Interactive Plotly Dash web dashboard
├── powerbi/
│   └── POWERBI_SETUP.md        # Step-by-step Power BI guide
├── requirements.txt
└── README.md
```

---

## 🚀 Quick Start

### 1. Clone the repo
```bash
git clone https://github.com/kashishkumari18/ecommerce-analytics.git
cd ecommerce-analytics
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Download & process the data
```bash
python src/download_data.py        # Downloads 1M+ records from UCI
python src/clean_data.py           # Cleans and engineers features
python src/export_for_powerbi.py   # Generates 6 CSVs for analysis
```

### 4. Launch the web dashboard
```bash
python dashboard/app.py
```
Open **http://localhost:8050** in your browser.

### 5. Power BI Dashboard
See [`powerbi/POWERBI_SETUP.md`](powerbi/POWERBI_SETUP.md) for complete step-by-step instructions.

---

## 📈 Dashboard Pages

| Page | Insights |
|------|---------|
| 🏠 **Overview** | Total Revenue, Orders, Customers, AOV KPIs + trend lines |
| 📈 **Sales Trends** | Monthly revenue, order volume, sales heatmap by hour/day |
| 📦 **Products** | Top products by revenue, interactive N filter |
| 👥 **Customers** | RFM segments (Champions → Lost), scatter plot |
| 🌍 **Geography** | World choropleth map, country revenue breakdown |

---

## 🔍 Key Analyses Performed

- **Revenue trend analysis** — Monthly revenue & order volume over 2 years
- **RFM Customer Segmentation** — Customers classified as Champions, Loyal, At Risk, Lost
- **Product performance** — Top products by revenue & quantity
- **Geographic analysis** — Revenue distribution across 40+ countries
- **Hourly heatmap** — Best days/hours to run promotions
- **AOV tracking** — Average order value over time

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Data pipeline |
| Pandas / NumPy | Data cleaning & analysis |
| Plotly / Dash | Interactive web dashboard |
| ucimlrepo | Dataset download |
| Power BI Desktop | BI dashboard (see guide) |
| Git / GitHub | Version control |

---

## 👤 Author

**Kashish Kumari** — [@kashishkumari18](https://github.com/kashishkumari18)

---

## 📄 License & Citation

Dataset: Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository.  
https://doi.org/10.24432/C5CG6D — Licensed under CC BY 4.0
