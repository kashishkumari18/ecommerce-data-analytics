# 🛒 E-Commerce Data Analytics Project

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
  <img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white"/>
  <img src="https://img.shields.io/badge/Dataset-Real%20Superstore-brightgreen?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Status-Complete-success?style=for-the-badge"/>
</p>

<p align="center">
  <strong>End-to-end e-commerce analytics on 9,994 real orders — RFM segmentation, seasonal trends, profit margin analysis, and 8 data-backed business recommendations.</strong>
</p>

---

## Problem Statement

> **"Analyze an e-commerce dataset to identify sales trends, customer behavior, and business insights that can help improve revenue and customer retention."**

---

## Dataset

| Detail | Value |
|--------|-------|
| Source | Sample Superstore (real retail dataset) |
| Records | 9,994 orders |
| Customers | 793 unique |
| Time Period | Jan 2014 – Dec 2017 |
| Total Revenue | $2,297,201 |
| Total Profit | $286,397 |

---

## Project Structure

```
ecommerce-analytics/
├── data/ecommerce_sales.csv
├── outputs/          # 12 charts
├── dashboard/        # Interactive web dashboard
├── ecommerce_analysis.py
└── README.md
```

---

## Tools Used

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Core language |
| Pandas | Cleaning, transformation, RFM scoring |
| Matplotlib | 12 static charts |
| Chart.js | 13 interactive dashboard charts |
| HTML/CSS/JS | Web dashboard |

---

## Getting Started

```bash
pip install pandas matplotlib seaborn
python ecommerce_analysis.py

# View dashboard:
cd dashboard && python -m http.server 8000
```

---

## Key Insights

### Sales KPIs
| Metric | Value |
|--------|-------|
| Total Revenue | $2,297,201 |
| Total Profit | $286,397 |
| Avg Order Value | $458.61 |
| Profit Margin | 12.5% |
| YoY Growth (2014→2017) | +51% |

### RFM Customer Segmentation
| Segment | Customers | Avg Revenue |
|---------|-----------|-------------|
| Champions | 124 | $5,221 |
| Loyal Customers | 254 | $3,869 |
| Potential Loyalists | 141 | $2,484 |
| At Risk | 194 | $1,371 |
| Lost | 80 | $635 |

### Key Findings
- Technology is the highest-margin category
- Tables sub-category generates **negative profit**
- Discounts above 20% consistently cause losses
- Q4 is peak quarter every year — 30-40% of annual revenue
- West region leads; South & Central have growth potential

---

## Business Recommendations

| # | Recommendation | Impact |
|---|---------------|--------|
| 1 | Cap discounts at 20% | Recover $50K+ annual profit |
| 2 | Expand Technology catalog | Highest margin category |
| 3 | Re-engage At Risk customers | 194 customers × $1,371 avg |
| 4 | VIP loyalty for Champions | Retain $5,221/customer segment |
| 5 | Maximize Q4 marketing | Peak revenue quarter |
| 6 | Audit Tables sub-category | Biggest profit drain |
| 7 | Expand South & Central | Underpenetrated regions |
| 8 | Free shipping threshold | Increase avg order value |

---

## Dashboard

Interactive web dashboard with 13 Chart.js charts covering all KPIs, RFM segmentation, trends, profit analysis, and business recommendations.

---

## Author

**Kashish Kumari**

[![GitHub](https://img.shields.io/badge/GitHub-kashishkumari18-181717?style=flat&logo=github)](https://github.com/kashishkumari18)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat&logo=linkedin)](https://linkedin.com/in/kashish-kumari-a8b664386/)

---

<p align="center">⭐ Star this repo if you found it useful!</p>
