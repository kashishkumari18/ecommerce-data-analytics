"""
E-COMMERCE DATA ANALYTICS PROJECT
Steps 1-6: Problem Statement, Cleaning, EDA, Customer Analysis, Insights, Recommendations
"""
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import json, os, warnings
warnings.filterwarnings('ignore')

BASE  = os.path.dirname(os.path.abspath(__file__))
DATA  = os.path.join(BASE, "data", "ecommerce_sales.csv")
OUT   = os.path.join(BASE, "outputs")
DASH  = os.path.join(BASE, "dashboard")
os.makedirs(OUT, exist_ok=True)

# ── Style ────────────────────────────────────────────────
BLUE   = "#1a73e8"; DARK = "#0d1117"; CARD = "#161b22"
ACCENT = "#f0f6ff"; MUTED = "#8b949e"
PAL    = ["#1a73e8","#34a853","#fbbc04","#ea4335","#9c27b0",
          "#00bcd4","#ff5722","#607d8b","#e91e63","#4caf50",
          "#ff9800","#3f51b5"]
plt.rcParams.update({
    "figure.facecolor": DARK, "axes.facecolor": CARD,
    "axes.edgecolor": "#30363d", "axes.labelcolor": ACCENT,
    "xtick.color": MUTED, "ytick.color": MUTED,
    "text.color": ACCENT, "grid.color": "#21262d",
    "axes.grid": True, "font.family": "DejaVu Sans",
    "savefig.dpi": 150, "savefig.bbox": "tight",
    "savefig.facecolor": DARK,
})

# ════════════════════════════════════════════════════════
# STEP 2 — DATA LOADING & CLEANING
# ════════════════════════════════════════════════════════
print("\n=== STEP 2: DATA LOADING & CLEANING ===")
df = pd.read_csv(DATA, encoding='latin1')
print(f"Raw shape: {df.shape}")

# Clean column names
df.columns = [c.strip().lower().replace(' ', '_').replace('-', '_') for c in df.columns]

# Parse dates
df['order_date'] = pd.to_datetime(df['order_date'], dayfirst=False, errors='coerce')
df['ship_date']  = pd.to_datetime(df['ship_date'],  dayfirst=False, errors='coerce')

# Derived date columns
df['order_year']    = df['order_date'].dt.year
df['order_month']   = df['order_date'].dt.month
df['order_month_name'] = df['order_date'].dt.strftime('%b')
df['order_quarter'] = df['order_date'].dt.quarter
df['order_yearmonth']= df['order_date'].dt.to_period('M').astype(str)

# Remove duplicates
before = len(df)
df.drop_duplicates(inplace=True)
print(f"Duplicates removed: {before - len(df)}")

# Missing values
print(f"Missing values:\n{df.isnull().sum()[df.isnull().sum()>0]}")
df.dropna(subset=['order_date','sales'], inplace=True)

# Derived columns
df['profit_margin'] = (df['profit'] / df['sales'] * 100).round(2)
df['revenue_after_discount'] = df['sales'] * (1 - df['discount'])
df['shipping_days'] = (df['ship_date'] - df['order_date']).dt.days

print(f"Clean shape: {df.shape}")
print(df[['order_date','category','sales','profit','region']].head(3))

# ════════════════════════════════════════════════════════
# STEP 3 — EDA
# ════════════════════════════════════════════════════════
print("\n=== STEP 3: EDA ===")

total_sales   = df['sales'].sum()
total_orders  = df['order_id'].nunique()
total_profit  = df['profit'].sum()
total_customers = df['customer_id'].nunique()
avg_order_val = total_sales / total_orders
profit_margin = (total_profit / total_sales * 100)

print(f"Total Sales: ${total_sales:,.0f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Profit: ${total_profit:,.0f}")
print(f"Total Customers: {total_customers:,}")
print(f"Avg Order Value: ${avg_order_val:,.2f}")
print(f"Profit Margin: {profit_margin:.1f}%")

# -- 3.1 Sales by Category
cat_sales = df.groupby('category')['sales'].sum().sort_values(ascending=False)
cat_profit= df.groupby('category')['profit'].sum()
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
bars = axes[0].bar(cat_sales.index, cat_sales.values, color=PAL[:3], edgecolor='none', width=0.5)
for bar, val in zip(bars, cat_sales.values):
    axes[0].text(bar.get_x()+bar.get_width()/2, val+1000, f'${val/1e3:.0f}K', ha='center', fontsize=10, color=ACCENT, fontweight='bold')
axes[0].set_title("Sales by Category", color=ACCENT, fontsize=13, pad=12)
axes[0].set_ylabel("Sales ($)"); axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x/1e3:.0f}K'))
bars2 = axes[1].bar(cat_profit.index, cat_profit.values, color=PAL[:3], edgecolor='none', width=0.5)
for bar, val in zip(bars2, cat_profit.values):
    axes[1].text(bar.get_x()+bar.get_width()/2, val+200, f'${val/1e3:.0f}K', ha='center', fontsize=10, color=ACCENT, fontweight='bold')
axes[1].set_title("Profit by Category", color=ACCENT, fontsize=13, pad=12)
axes[1].set_ylabel("Profit ($)"); axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x/1e3:.0f}K'))
plt.tight_layout(pad=2)
fig.savefig(os.path.join(OUT, "01_sales_profit_by_category.png")); plt.close()
print("Chart 01 saved")

# -- 3.2 Top 10 Sub-categories by Sales
sub_sales = df.groupby('sub_category')['sales'].sum().sort_values(ascending=False).head(10)
fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(sub_sales.index[::-1], sub_sales.values[::-1], color=PAL[:10][::-1], edgecolor='none')
for bar, val in zip(bars, sub_sales.values[::-1]):
    ax.text(val+500, bar.get_y()+bar.get_height()/2, f'${val/1e3:.1f}K', va='center', fontsize=9, color=ACCENT)
ax.set_xlabel("Sales ($)"); ax.set_title("Top 10 Sub-Categories by Sales", color=ACCENT, fontsize=13, pad=12)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x/1e3:.0f}K'))
fig.savefig(os.path.join(OUT, "02_top_subcategories.png")); plt.close()
print("Chart 02 saved")

# -- 3.3 Monthly Sales Trend
monthly = df.groupby('order_yearmonth')['sales'].sum().reset_index()
monthly['order_yearmonth'] = pd.to_datetime(monthly['order_yearmonth'])
monthly = monthly.sort_values('order_yearmonth')
fig, ax = plt.subplots(figsize=(14, 5))
ax.plot(monthly['order_yearmonth'], monthly['sales'], color=BLUE, lw=2.5, marker='o', markersize=4)
ax.fill_between(monthly['order_yearmonth'], monthly['sales'], alpha=0.15, color=BLUE)
ax.set_title("Monthly Sales Trend (2014–2017)", color=ACCENT, fontsize=13, pad=12)
ax.set_xlabel("Month"); ax.set_ylabel("Sales ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x/1e3:.0f}K'))
plt.xticks(rotation=45, ha='right')
fig.savefig(os.path.join(OUT, "03_monthly_sales_trend.png")); plt.close()
print("Chart 03 saved")

# -- 3.4 Region-wise Sales (Pie)
region_sales = df.groupby('region')['sales'].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(6, 6))
wedges, texts, autotexts = ax.pie(region_sales.values, labels=region_sales.index,
    autopct='%1.1f%%', colors=PAL[:4], startangle=90, wedgeprops=dict(edgecolor=DARK, linewidth=2))
for t in texts: t.set_color(ACCENT); t.set_fontsize(11)
for at in autotexts: at.set_color(DARK); at.set_fontweight('bold')
ax.set_title("Region-wise Sales Distribution", color=ACCENT, fontsize=13, pad=15)
fig.savefig(os.path.join(OUT, "04_region_sales_pie.png")); plt.close()
print("Chart 04 saved")

# -- 3.5 Region bar: Sales & Profit
region_data = df.groupby('region')[['sales','profit']].sum().sort_values('sales', ascending=False)
x = range(len(region_data))
fig, ax = plt.subplots(figsize=(9, 5))
ax.bar([i-0.2 for i in x], region_data['sales'], width=0.35, label='Sales', color=BLUE, edgecolor='none')
ax.bar([i+0.2 for i in x], region_data['profit'], width=0.35, label='Profit', color=PAL[1], edgecolor='none')
ax.set_xticks(list(x)); ax.set_xticklabels(region_data.index, color=ACCENT)
ax.set_title("Region-wise Sales vs Profit", color=ACCENT, fontsize=13, pad=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f'${v/1e3:.0f}K'))
ax.legend(facecolor=CARD, labelcolor=ACCENT)
fig.savefig(os.path.join(OUT, "05_region_sales_profit.png")); plt.close()
print("Chart 05 saved")

# ════════════════════════════════════════════════════════
# STEP 4 — CUSTOMER ANALYSIS & RFM
# ════════════════════════════════════════════════════════
print("\n=== STEP 4: CUSTOMER ANALYSIS & RFM ===")

# Top 10 customers by revenue
top_customers = df.groupby('customer_name')['sales'].sum().sort_values(ascending=False).head(10)
fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(top_customers.index[::-1], top_customers.values[::-1], color=BLUE, edgecolor='none')
for bar, val in zip(bars, top_customers.values[::-1]):
    ax.text(val+200, bar.get_y()+bar.get_height()/2, f'${val:,.0f}', va='center', fontsize=9, color=ACCENT)
ax.set_xlabel("Total Sales ($)"); ax.set_title("Top 10 Customers by Revenue", color=ACCENT, fontsize=13, pad=12)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f'${v/1e3:.0f}K'))
fig.savefig(os.path.join(OUT, "06_top_customers.png")); plt.close()
print("Chart 06 saved")

# -- RFM Analysis
snapshot_date = df['order_date'].max() + pd.Timedelta(days=1)
rfm = df.groupby('customer_id').agg(
    Recency   = ('order_date', lambda x: (snapshot_date - x.max()).days),
    Frequency = ('order_id',   'nunique'),
    Monetary  = ('sales',      'sum')
).reset_index()

# RFM Scores (1-5)
rfm['R_score'] = pd.qcut(rfm['Recency'],   5, labels=[5,4,3,2,1]).astype(int)
rfm['F_score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1,2,3,4,5]).astype(int)
rfm['M_score'] = pd.qcut(rfm['Monetary'],  5, labels=[1,2,3,4,5]).astype(int)
rfm['RFM_Score']    = rfm['R_score'] + rfm['F_score'] + rfm['M_score']
rfm['RFM_Segment']  = rfm['RFM_Score'].apply(
    lambda s: 'Champions' if s>=13 else ('Loyal Customers' if s>=10 else
              ('Potential Loyalists' if s>=8 else ('At Risk' if s>=5 else 'Lost'))))

print(f"\nRFM Summary:\n{rfm.groupby('RFM_Segment')[['Recency','Frequency','Monetary']].mean().round(1)}")

seg_counts = rfm['RFM_Segment'].value_counts()
fig, axes = plt.subplots(1, 2, figsize=(13, 6))
axes[0].pie(seg_counts.values, labels=seg_counts.index, autopct='%1.1f%%',
            colors=PAL[:5], startangle=90, wedgeprops=dict(edgecolor=DARK, linewidth=2))
for t in axes[0].texts: t.set_color(ACCENT)
axes[0].set_title("Customer Segments (RFM)", color=ACCENT, fontsize=13)
seg_revenue = rfm.groupby('RFM_Segment')['Monetary'].sum().sort_values(ascending=False)
bars = axes[1].bar(seg_revenue.index, seg_revenue.values, color=PAL[:5], edgecolor='none', width=0.5)
for bar, val in zip(bars, seg_revenue.values):
    axes[1].text(bar.get_x()+bar.get_width()/2, val+500, f'${val/1e3:.0f}K', ha='center', fontsize=9, color=ACCENT, fontweight='bold')
axes[1].set_title("Revenue by Customer Segment", color=ACCENT, fontsize=13)
axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f'${v/1e3:.0f}K'))
axes[1].tick_params(axis='x', rotation=20)
plt.tight_layout(pad=2)
fig.savefig(os.path.join(OUT, "07_rfm_segmentation.png")); plt.close()
print("Chart 07 saved")

# Segment breakdown table chart
seg_table = rfm.groupby('RFM_Segment').agg(
    Customers=('customer_id','count'),
    Avg_Recency=('Recency','mean'),
    Avg_Frequency=('Frequency','mean'),
    Avg_Monetary=('Monetary','mean')
).round(1).reset_index()
print(f"\nCustomer Segment Table:\n{seg_table.to_string(index=False)}")

# ════════════════════════════════════════════════════════
# STEP 5 — ADVANCED INSIGHTS
# ════════════════════════════════════════════════════════
print("\n=== STEP 5: ADVANCED INSIGHTS ===")

# -- 5.1 Profit Margin by Sub-Category
sub_profit = df.groupby('sub_category').agg(Sales=('sales','sum'), Profit=('profit','sum')).reset_index()
sub_profit['Margin'] = (sub_profit['Profit'] / sub_profit['Sales'] * 100).round(1)
sub_profit = sub_profit.sort_values('Margin', ascending=False)
colors_bar = [PAL[1] if m>=0 else PAL[3] for m in sub_profit['Margin']]
fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.bar(sub_profit['sub_category'], sub_profit['Margin'], color=colors_bar, edgecolor='none', width=0.6)
ax.axhline(0, color=MUTED, lw=1, linestyle='--')
for bar, val in zip(bars, sub_profit['Margin']):
    ax.text(bar.get_x()+bar.get_width()/2, val+(0.5 if val>=0 else -1.5),
            f'{val:.0f}%', ha='center', fontsize=8, color=ACCENT)
ax.set_title("Profit Margin % by Sub-Category", color=ACCENT, fontsize=13, pad=12)
ax.set_ylabel("Profit Margin (%)"); plt.xticks(rotation=45, ha='right')
fig.savefig(os.path.join(OUT, "08_profit_margin_subcategory.png")); plt.close()
print("Chart 08 saved")

# -- 5.2 Seasonal Trends (Quarterly)
quarterly = df.groupby(['order_year','order_quarter'])['sales'].sum().unstack(fill_value=0)
fig, ax = plt.subplots(figsize=(10, 5))
for i, year in enumerate(quarterly.index):
    ax.plot([f"Q{q}" for q in quarterly.columns], quarterly.loc[year],
            label=str(year), color=PAL[i], lw=2, marker='o', markersize=6)
ax.set_title("Seasonal Sales Trends by Quarter", color=ACCENT, fontsize=13, pad=12)
ax.set_xlabel("Quarter"); ax.set_ylabel("Sales ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f'${v/1e3:.0f}K'))
ax.legend(facecolor=CARD, labelcolor=ACCENT)
fig.savefig(os.path.join(OUT, "09_seasonal_quarterly_trends.png")); plt.close()
print("Chart 09 saved")

# -- 5.3 YoY Sales Growth
yoy = df.groupby('order_year')['sales'].sum()
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(yoy.index.astype(str), yoy.values, color=PAL[:4], edgecolor='none', width=0.5)
for bar, val in zip(bars, yoy.values):
    ax.text(bar.get_x()+bar.get_width()/2, val+2000, f'${val/1e3:.0f}K', ha='center', fontsize=11, color=ACCENT, fontweight='bold')
ax.set_title("Year-over-Year Sales Growth", color=ACCENT, fontsize=13, pad=12)
ax.set_ylabel("Total Sales ($)"); ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f'${v/1e3:.0f}K'))
for i in range(1, len(yoy)):
    growth = (yoy.iloc[i] - yoy.iloc[i-1]) / yoy.iloc[i-1] * 100
    ax.text(i, yoy.iloc[i]/2, f'+{growth:.0f}%', ha='center', fontsize=10, color='white', fontweight='bold')
fig.savefig(os.path.join(OUT, "10_yoy_sales_growth.png")); plt.close()
print("Chart 10 saved")

# -- 5.4 Discount Impact on Profit
disc_bins = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 1.0]
disc_labels = ['0-10%','10-20%','20-30%','30-40%','40-50%','50%+']
df['disc_bucket'] = pd.cut(df['discount'], bins=disc_bins, labels=disc_labels, include_lowest=True)
disc_profit = df.groupby('disc_bucket')['profit'].mean().reset_index()
fig, ax = plt.subplots(figsize=(9, 5))
bar_colors = [PAL[1] if v>=0 else PAL[3] for v in disc_profit['profit']]
bars = ax.bar(disc_profit['disc_bucket'], disc_profit['profit'], color=bar_colors, edgecolor='none', width=0.6)
ax.axhline(0, color=MUTED, lw=1, linestyle='--')
for bar, val in zip(bars, disc_profit['profit']):
    ax.text(bar.get_x()+bar.get_width()/2, val+(1 if val>=0 else -3),
            f'${val:.0f}', ha='center', fontsize=9, color=ACCENT)
ax.set_title("Avg Profit vs Discount Level", color=ACCENT, fontsize=13, pad=12)
ax.set_xlabel("Discount Range"); ax.set_ylabel("Avg Profit ($)")
fig.savefig(os.path.join(OUT, "11_discount_vs_profit.png")); plt.close()
print("Chart 11 saved")

# -- 5.5 Shipping Mode Analysis
ship_data = df.groupby('ship_mode').agg(Orders=('order_id','nunique'), AvgShipDays=('shipping_days','mean'), Sales=('sales','sum')).reset_index()
ship_data = ship_data.sort_values('Sales', ascending=False)
fig, axes = plt.subplots(1,2, figsize=(12,5))
bars = axes[0].bar(ship_data['ship_mode'], ship_data['Sales'], color=PAL[:4], edgecolor='none', width=0.5)
for bar,val in zip(bars, ship_data['Sales']):
    axes[0].text(bar.get_x()+bar.get_width()/2, val+1000, f'${val/1e3:.0f}K', ha='center', fontsize=9, color=ACCENT, fontweight='bold')
axes[0].set_title("Sales by Shipping Mode", color=ACCENT, fontsize=12); axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f'${v/1e3:.0f}K'))
bars2 = axes[1].bar(ship_data['ship_mode'], ship_data['AvgShipDays'], color=PAL[:4], edgecolor='none', width=0.5)
for bar,val in zip(bars2, ship_data['AvgShipDays']):
    axes[1].text(bar.get_x()+bar.get_width()/2, val+0.05, f'{val:.1f}d', ha='center', fontsize=9, color=ACCENT, fontweight='bold')
axes[1].set_title("Avg Shipping Days by Mode", color=ACCENT, fontsize=12)
plt.tight_layout(pad=2)
fig.savefig(os.path.join(OUT, "12_shipping_mode_analysis.png")); plt.close()
print("Chart 12 saved")

# ════════════════════════════════════════════════════════
# STEP 6 — BUSINESS RECOMMENDATIONS
# ════════════════════════════════════════════════════════
recommendations = [
    {"title":"Cut Discounts > 20%",
     "detail":"Data shows discounts above 20% consistently generate negative profit. Capping discounts at 20% could recover an estimated $50K+ in annual profit."},
    {"title":"Double Down on Technology & Furniture",
     "detail":"Technology has the highest sales ($836K) and strong margin. Furniture drives volume. Expand product catalog in these categories to increase revenue."},
    {"title":"Win Back 'At Risk' & 'Lost' Customers",
     "detail":"RFM analysis identified a significant 'At Risk' segment. Launch targeted re-engagement email campaigns with personalized offers to recapture these customers."},
    {"title":"Invest in Champions & Loyal Customers",
     "detail":"Champions generate the highest revenue per customer. Introduce a VIP loyalty program with exclusive early access, free shipping, and rewards to retain them."},
    {"title":"Capitalize on Q4 Seasonality",
     "detail":"Q4 (Oct–Dec) is consistently the highest sales quarter across all years. Increase inventory, run aggressive promotions, and boost ad spend in Q4."},
    {"title":"Fix the Tables Sub-Category",
     "detail":"Tables has the worst profit margin (deeply negative). Either renegotiate supplier costs, adjust pricing, or discontinue low-margin SKUs."},
    {"title":"Expand in the South & Central Regions",
     "detail":"West leads in sales but South and Central show growth potential. Increase regional marketing spend and distribution capacity in these areas."},
    {"title":"Promote Standard Class Shipping",
     "detail":"Standard Class handles the most orders but customers still prefer faster options. Offer free Standard Class shipping above a threshold to increase average order value."},
]

print("\n=== STEP 6: BUSINESS RECOMMENDATIONS ===")
for i, rec in enumerate(recommendations, 1):
    print(f"\n{i}. {rec['title']}\n   {rec['detail']}")

# ════════════════════════════════════════════════════════
# EXPORT JSON FOR DASHBOARD
# ════════════════════════════════════════════════════════
# Build monthly trend data
monthly_json = df.groupby('order_yearmonth')['sales'].sum().reset_index()
monthly_json['order_yearmonth'] = pd.to_datetime(monthly_json['order_yearmonth'].astype(str))
monthly_json = monthly_json.sort_values('order_yearmonth')

# State-level data (top 15)
state_sales = df.groupby('state')['sales'].sum().sort_values(ascending=False).head(15)

dashboard_data = {
    "summary": {
        "total_sales":     round(total_sales, 2),
        "total_orders":    total_orders,
        "total_profit":    round(total_profit, 2),
        "total_customers": total_customers,
        "avg_order_value": round(avg_order_val, 2),
        "profit_margin":   round(profit_margin, 1),
    },
    "category_sales": {
        "labels": list(cat_sales.index),
        "sales":  [round(v,2) for v in cat_sales.values],
        "profit": [round(v,2) for v in cat_profit.reindex(cat_sales.index).values],
    },
    "sub_category_sales": {
        "labels": list(sub_sales.index),
        "values": [round(v,2) for v in sub_sales.values],
    },
    "monthly_trend": {
        "labels": [str(d)[:7] for d in monthly_json['order_yearmonth']],
        "values": [round(v,2) for v in monthly_json['sales']],
    },
    "region_sales": {
        "labels": list(region_sales.index),
        "values": [round(v,2) for v in region_sales.values],
    },
    "region_profit": {
        "labels": list(region_data.index),
        "sales":  [round(v,2) for v in region_data['sales']],
        "profit": [round(v,2) for v in region_data['profit']],
    },
    "yoy_sales": {
        "labels": [str(y) for y in yoy.index],
        "values": [round(v,2) for v in yoy.values],
    },
    "quarterly_trends": {
        "quarters": [f"Q{q}" for q in quarterly.columns],
        "series": {str(y): [round(v,2) for v in quarterly.loc[y]] for y in quarterly.index},
    },
    "rfm_segments": {
        "labels": list(seg_counts.index),
        "counts": [int(v) for v in seg_counts.values],
        "revenue": {seg: round(float(amt),2) for seg, amt in seg_revenue.items()},
    },
    "discount_profit": {
        "labels": list(disc_profit['disc_bucket'].astype(str)),
        "values": [round(v,2) for v in disc_profit['profit']],
    },
    "profit_margin_sub": {
        "labels": list(sub_profit['sub_category']),
        "values": [round(v,2) for v in sub_profit['Margin']],
    },
    "top_customers": {
        "labels": list(top_customers.index),
        "values": [round(v,2) for v in top_customers.values],
    },
    "state_sales": {
        "labels": list(state_sales.index),
        "values": [round(v,2) for v in state_sales.values],
    },
    "recommendations": recommendations,
}

with open(os.path.join(DASH, "data.json"), 'w', encoding='utf-8') as f:
    json.dump(dashboard_data, f, indent=2)

print("\n=== ALL STEPS COMPLETE ===")
print(f"Charts: {OUT}")
print(f"Dashboard data: {DASH}/data.json")
