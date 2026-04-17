# 📊 Power BI Setup Guide — E-Commerce Analytics

## Step 1: Open Power BI Desktop
Download free from: https://powerbi.microsoft.com/desktop/

---

## Step 2: Import the CSV Files

1. Open Power BI Desktop
2. Click **Home → Get Data → Text/CSV**
3. Import each of these files from `data/processed/`:

| File | Use For |
|------|---------|
| `monthly_sales.csv` | Sales Trends page |
| `product_sales.csv` | Product Performance page |
| `country_sales.csv` | Geographic Analysis page |
| `customer_rfm.csv` | Customer Analytics page |
| `hourly_trends.csv` | Heatmap / Operations page |
| `summary_kpis.csv` | Executive Summary cards |

---

## Step 3: Dashboard Pages to Build

### Page 1 — Executive Summary
- **KPI Cards** (from `summary_kpis.csv`):
  - Total Revenue, Total Orders, Unique Customers, Avg Order Value
- **Line chart**: Revenue over time (from `monthly_sales.csv`)
- **Slicer**: Year filter

### Page 2 — Sales Trends
- **Line chart**: Monthly Revenue (`monthly_sales.csv` → YearMonth vs Revenue)
- **Clustered bar**: Monthly Orders (`monthly_sales.csv` → YearMonth vs Orders)
- **Line chart**: AOV over time (YearMonth vs AOV)

### Page 3 — Product Performance
- **Bar chart (horizontal)**: Top 20 products by Revenue (`product_sales.csv`, sort by Revenue DESC)
- **Treemap**: Revenue by Description
- **Table**: All products with Revenue, Quantity, Orders columns

### Page 4 — Customer Analytics
- **Donut chart**: Customer Segment distribution (`customer_rfm.csv` → Segment count)
- **Bar chart**: Average Monetary by Segment
- **Scatter chart**: Recency vs Monetary (bubble size = Frequency)

### Page 5 — Geographic Analysis
- **Filled Map**: Country → Revenue (`country_sales.csv`)
- **Bar chart**: Top 10 countries by Revenue
- **Table**: Country, Revenue, Orders, Revenue_Pct

---

## Step 4: Apply Styling

### Recommended Theme
- Background: `#0d1117` (dark)
- Accent colour: `#58a6ff` (blue)
- Font: Segoe UI or use a custom theme

### Download Dark Theme
You can download a free dark Power BI theme from:
https://community.powerbi.com/t5/Themes-Gallery/Dark-Mode/td-p/

---

## Step 5: Add DAX Measures (Optional Advanced)

```dax
-- Revenue YoY Growth %
Revenue YoY % = 
DIVIDE(
    [Total Revenue] - CALCULATE([Total Revenue], SAMEPERIODLASTYEAR('monthly_sales'[YearMonth])),
    CALCULATE([Total Revenue], SAMEPERIODLASTYEAR('monthly_sales'[YearMonth]))
) * 100

-- Customer Retention Rate
Retention Rate = 
DIVIDE(
    CALCULATE(DISTINCTCOUNT('customer_rfm'[CustomerID]), 'customer_rfm'[Segment] <> "Lost"),
    DISTINCTCOUNT('customer_rfm'[CustomerID])
) * 100
```

---

## Step 6: Export & Share

- **File → Export → PDF** to share as a static report
- **Publish to Power BI Service** (free account at app.powerbi.com) to share online
