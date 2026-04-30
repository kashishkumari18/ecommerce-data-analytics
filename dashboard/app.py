"""
app.py — E-Commerce Sales Analytics Dashboard
==============================================
Interactive Plotly Dash dashboard with 5 analysis pages.
Uses real UCI Online Retail II data (UK online retailer 2009-2011).

Compatible with Plotly 6.x and Dash 3.x.

Run with: python dashboard/app.py
Open at:  http://localhost:8050
"""

import os, sys
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import dash
from dash import dcc, html, Input, Output

# ── Paths ─────────────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC_DIR = os.path.join(BASE_DIR, "data", "processed")

# ── Colours ───────────────────────────────────────────────────────────────────
BG_DARK  = "#0d1117"
BG_CARD  = "#161b22"
BG_CARD2 = "#1c2333"
BLUE     = "#58a6ff"
GREEN    = "#3fb950"
PURPLE   = "#bc8cff"
ORANGE   = "#f78166"
YELLOW   = "#e3b341"
TEXT     = "#e6edf3"
MUTED    = "#8b949e"
BORDER   = "#30363d"
FONT     = "Inter, sans-serif"
PALETTE  = [BLUE, GREEN, PURPLE, ORANGE, YELLOW,
            "#79c0ff", "#56d364", "#d2a8ff", "#ffa198", "#ffd700"]

AXIS_STYLE = dict(gridcolor=BORDER, linecolor=BORDER, zerolinewidth=0,
                  zerolinecolor=BORDER)
BASE_LAYOUT = dict(
    paper_bgcolor=BG_CARD,
    plot_bgcolor=BG_CARD,
    font=dict(color=TEXT, family=FONT),
    colorway=PALETTE,
    legend=dict(bgcolor=BG_CARD2, bordercolor=BORDER, borderwidth=1),
    hovermode="closest",
    margin=dict(l=55, r=25, t=55, b=45),
)


def apply_theme(fig, title="", height=340, margin=None):
    """Apply dark theme to a figure. Safe for Plotly 6.x."""
    layout = dict(BASE_LAYOUT)
    layout["title"] = dict(text=title, font=dict(size=15, color=TEXT))
    layout["height"] = height
    if margin:
        layout["margin"] = margin
    fig.update_layout(**layout)
    fig.update_xaxes(**AXIS_STYLE)
    fig.update_yaxes(**AXIS_STYLE)
    return fig


# ── Data ──────────────────────────────────────────────────────────────────────
def load_data():
    needed = ["monthly_sales.csv", "product_sales.csv", "country_sales.csv",
              "customer_rfm.csv", "hourly_trends.csv", "summary_kpis.csv"]
    if any(not os.path.exists(os.path.join(PROC_DIR, f)) for f in needed):
        print("[INFO] Running data pipeline first...")
        sys.path.insert(0, os.path.join(BASE_DIR, "src"))
        from export_for_powerbi import main as run_pipeline
        run_pipeline()
    return (
        pd.read_csv(os.path.join(PROC_DIR, "monthly_sales.csv")),
        pd.read_csv(os.path.join(PROC_DIR, "product_sales.csv")),
        pd.read_csv(os.path.join(PROC_DIR, "country_sales.csv")),
        pd.read_csv(os.path.join(PROC_DIR, "customer_rfm.csv")),
        pd.read_csv(os.path.join(PROC_DIR, "hourly_trends.csv")),
        pd.read_csv(os.path.join(PROC_DIR, "summary_kpis.csv")),
    )

monthly, products, country, rfm, hourly, kpis = load_data()

def kv(name):
    r = kpis[kpis["KPI"] == name]
    return r["Value"].values[0] if len(r) else "N/A"


# ── Charts ────────────────────────────────────────────────────────────────────

def chart_revenue_trend():
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=monthly["YearMonth"], y=monthly["Orders"],
        name="Orders", yaxis="y2",
        marker_color="rgba(63,185,80,0.30)",
    ))
    fig.add_trace(go.Scatter(
        x=monthly["YearMonth"], y=monthly["Revenue"],
        mode="lines+markers", name="Revenue (£)",
        line=dict(color=BLUE, width=2.5),
        marker=dict(size=6),
        fill="tozeroy", fillcolor="rgba(88,166,255,0.10)",
    ))
    fig.update_layout(
        paper_bgcolor=BG_CARD, plot_bgcolor=BG_CARD,
        font=dict(color=TEXT, family=FONT),
        colorway=PALETTE,
        title=dict(text="Monthly Revenue & Orders", font=dict(size=15, color=TEXT)),
        height=320,
        hovermode="x unified",
        margin=dict(l=60, r=70, t=55, b=45),
        legend=dict(orientation="h", y=1.12, x=0,
                    bgcolor=BG_CARD2, bordercolor=BORDER, borderwidth=1),
        yaxis=dict(title="Revenue (£)", **AXIS_STYLE),
        yaxis2=dict(title="Orders", overlaying="y", side="right",
                    showgrid=False, **AXIS_STYLE),
        xaxis=dict(**AXIS_STYLE),
    )
    return fig


def chart_aov():
    fig = go.Figure(go.Scatter(
        x=monthly["YearMonth"], y=monthly["AOV"],
        mode="lines+markers",
        line=dict(color=YELLOW, width=2.5),
        marker=dict(size=6, color=YELLOW),
        fill="tozeroy", fillcolor="rgba(227,179,65,0.10)",
    ))
    fig.update_layout(
        paper_bgcolor=BG_CARD, plot_bgcolor=BG_CARD,
        font=dict(color=TEXT, family=FONT),
        title=dict(text="Average Order Value (AOV)", font=dict(size=15, color=TEXT)),
        height=265, margin=dict(l=60, r=25, t=55, b=45),
        yaxis=dict(title="AOV (£)", **AXIS_STYLE),
        xaxis=dict(**AXIS_STYLE),
    )
    return fig


def chart_customer_growth():
    fig = go.Figure(go.Scatter(
        x=monthly["YearMonth"], y=monthly["Customers"],
        mode="lines+markers",
        line=dict(color=GREEN, width=2.5),
        marker=dict(size=6, color=GREEN),
        fill="tozeroy", fillcolor="rgba(63,185,80,0.10)",
    ))
    fig.update_layout(
        paper_bgcolor=BG_CARD, plot_bgcolor=BG_CARD,
        font=dict(color=TEXT, family=FONT),
        title=dict(text="Unique Customers / Month", font=dict(size=15, color=TEXT)),
        height=265, margin=dict(l=60, r=25, t=55, b=45),
        yaxis=dict(title="Customers", **AXIS_STYLE),
        xaxis=dict(**AXIS_STYLE),
    )
    return fig


def chart_products(n=15):
    top = products.head(n).sort_values("Revenue")
    colors = [PALETTE[i % len(PALETTE)] for i in range(len(top))]
    fig = go.Figure(go.Bar(
        x=top["Revenue"],
        y=top["Description"].str[:45],
        orientation="h",
        marker=dict(color=colors),
        text=top["Revenue"].apply(lambda x: f"£{x:,.0f}"),
        textposition="outside",
        textfont=dict(color=MUTED, size=11),
    ))
    fig.update_layout(
        paper_bgcolor=BG_CARD, plot_bgcolor=BG_CARD,
        font=dict(color=TEXT, family=FONT),
        title=dict(text=f"Top {n} Products by Revenue", font=dict(size=15, color=TEXT)),
        height=max(420, n * 30),
        margin=dict(l=310, r=95, t=55, b=40),
        xaxis=dict(title="Revenue (£)", **AXIS_STYLE),
        yaxis=dict(**AXIS_STYLE),
    )
    return fig


def chart_country_map():
    fig = px.choropleth(
        country, locations="Country", locationmode="country names",
        color="Revenue", hover_name="Country",
        hover_data={"Orders": True, "Customers": True, "Revenue_Pct": True},
        color_continuous_scale=[[0, BG_CARD2], [0.3, PURPLE],
                                 [0.7, BLUE], [1, GREEN]],
        labels={"Revenue": "Revenue (£)", "Revenue_Pct": "% of Total"},
    )
    fig.update_layout(
        paper_bgcolor=BG_CARD,
        font=dict(color=TEXT, family=FONT),
        title=dict(text="Revenue by Country", font=dict(size=15, color=TEXT)),
        geo=dict(bgcolor=BG_DARK, lakecolor=BG_DARK, landcolor=BG_CARD2,
                 showframe=False, showcoastlines=True, coastlinecolor=BORDER),
        coloraxis_colorbar=dict(title="Revenue", tickfont=dict(color=MUTED)),
        margin=dict(l=0, r=0, t=50, b=0),
        height=420,
    )
    return fig


def chart_country_bar(top_n=10):
    top = country.head(top_n)
    fig = go.Figure(go.Bar(
        x=top["Country"], y=top["Revenue"],
        marker=dict(color=PALETTE[:top_n]),
        text=top["Revenue"].apply(lambda x: f"£{x:,.0f}"),
        textposition="outside",
        textfont=dict(color=MUTED, size=11),
    ))
    fig.update_layout(
        paper_bgcolor=BG_CARD, plot_bgcolor=BG_CARD,
        font=dict(color=TEXT, family=FONT),
        title=dict(text=f"Top {top_n} Countries by Revenue", font=dict(size=15, color=TEXT)),
        height=330, margin=dict(l=55, r=25, t=55, b=65),
        yaxis=dict(title="Revenue (£)", **AXIS_STYLE),
        xaxis=dict(**AXIS_STYLE),
    )
    return fig


def chart_rfm_donut_bar():
    seg = rfm.groupby("Segment").agg(
        Count=("CustomerID", "count"),
        AvgSpend=("Monetary", "mean"),
    ).reset_index().sort_values("Count", ascending=False)

    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=["Customer Count by Segment", "Avg Spend per Segment (£)"],
        specs=[[{"type": "pie"}, {"type": "bar"}]],
    )
    fig.add_trace(go.Pie(
        labels=seg["Segment"], values=seg["Count"],
        marker=dict(colors=PALETTE[:len(seg)]),
        hole=0.45, textinfo="label+percent",
        textfont=dict(color=TEXT),
    ), row=1, col=1)
    fig.add_trace(go.Bar(
        x=seg["Segment"], y=seg["AvgSpend"].round(0),
        marker=dict(color=PALETTE[:len(seg)]),
        text=seg["AvgSpend"].apply(lambda x: f"£{x:,.0f}"),
        textposition="outside",
        textfont=dict(color=MUTED, size=11),
    ), row=1, col=2)
    fig.update_layout(
        paper_bgcolor=BG_CARD, plot_bgcolor=BG_CARD,
        font=dict(color=TEXT, family=FONT),
        title=dict(text="Customer Segments — RFM Analysis", font=dict(size=15, color=TEXT)),
        showlegend=False, height=370,
        margin=dict(l=55, r=25, t=70, b=40),
    )
    # Use index-based axis updates for subplots (Plotly 6 safe)
    fig.update_xaxes(gridcolor=BORDER, linecolor=BORDER, zerolinewidth=0,
                     zerolinecolor=BORDER)
    fig.update_yaxes(gridcolor=BORDER, linecolor=BORDER, zerolinewidth=0,
                     zerolinecolor=BORDER)
    return fig


def chart_rfm_scatter():
    sample = rfm.sample(min(2000, len(rfm)), random_state=42)
    fig = px.scatter(
        sample, x="Recency", y="Monetary",
        size="Frequency", color="Segment",
        color_discrete_sequence=PALETTE,
        hover_data={"CustomerID": True, "RFM_Score": True},
        labels={"Recency": "Days Since Last Purchase", "Monetary": "Total Spend (£)"},
    )
    fig.update_layout(
        paper_bgcolor=BG_CARD, plot_bgcolor=BG_CARD,
        font=dict(color=TEXT, family=FONT),
        title=dict(text="RFM Scatter — Recency vs Spend (bubble = frequency)",
                   font=dict(size=15, color=TEXT)),
        legend=dict(bgcolor=BG_CARD2, bordercolor=BORDER, borderwidth=1),
        height=370, margin=dict(l=55, r=25, t=55, b=45),
    )
    fig.update_xaxes(**AXIS_STYLE)
    fig.update_yaxes(**AXIS_STYLE)
    return fig


def chart_heatmap():
    day_order = ["Monday", "Tuesday", "Wednesday", "Thursday",
                 "Friday", "Saturday", "Sunday"]
    pivot = hourly.pivot_table(index="DayOfWeek", columns="Hour",
                               values="Revenue", aggfunc="sum")
    pivot = pivot.reindex([d for d in day_order if d in pivot.index])
    fig = go.Figure(go.Heatmap(
        z=pivot.values,
        x=[f"{h:02d}:00" for h in pivot.columns],
        y=pivot.index.tolist(),
        colorscale=[[0, BG_CARD2], [0.35, PURPLE], [0.7, BLUE], [1, GREEN]],
        hovertemplate="<b>%{y} %{x}</b><br>Revenue: £%{z:,.0f}<extra></extra>",
    ))
    fig.update_layout(
        paper_bgcolor=BG_CARD, plot_bgcolor=BG_CARD,
        font=dict(color=TEXT, family=FONT),
        title=dict(text="Sales Heatmap — Revenue by Day & Hour",
                   font=dict(size=15, color=TEXT)),
        height=330, margin=dict(l=110, r=25, t=55, b=55),
        xaxis=dict(title="Hour of Day", **AXIS_STYLE),
        yaxis=dict(title="Day of Week", **AXIS_STYLE),
    )
    return fig


# ── UI helpers ────────────────────────────────────────────────────────────────
def kpi_card(label, value, icon, color):
    return html.Div([
        html.Div(icon,  style={"fontSize": "24px", "marginBottom": "5px"}),
        html.Div(value, style={"fontSize": "18px", "fontWeight": "700",
                               "color": color, "lineHeight": "1.2"}),
        html.Div(label, style={"fontSize": "11px", "color": MUTED, "marginTop": "4px",
                                "textTransform": "uppercase", "letterSpacing": "0.5px"}),
    ], style={
        "background": BG_CARD, "border": f"1px solid {BORDER}",
        "borderRadius": "12px", "padding": "16px 12px",
        "textAlign": "center", "flex": "1", "minWidth": "120px",
        "boxShadow": "0 3px 12px rgba(0,0,0,0.35)",
    })


def card(child, mb="16px"):
    return html.Div(child, style={
        "background": BG_CARD, "borderRadius": "12px",
        "border": f"1px solid {BORDER}", "padding": "10px",
        "marginBottom": mb,
    })


def graph(fig):
    return dcc.Graph(figure=fig, config={"displayModeBar": False})


# ── Pages ─────────────────────────────────────────────────────────────────────
def page_overview():
    return html.Div([
        html.Div([
            kpi_card("Total Revenue",   kv("Total Revenue (£)"),   "💷", GREEN),
            kpi_card("Total Orders",    kv("Total Orders"),         "📦", BLUE),
            kpi_card("Customers",       kv("Unique Customers"),     "👥", PURPLE),
            kpi_card("Products",        kv("Unique Products"),      "🛒", ORANGE),
            kpi_card("Avg Order Value", kv("Avg Order Value (£)"),  "📊", YELLOW),
            kpi_card("Top Country",     kv("Top Country"),          "🌍", GREEN),
        ], style={"display": "flex", "gap": "12px", "flexWrap": "wrap",
                  "marginBottom": "20px"}),
        card(graph(chart_revenue_trend())),
        html.Div([
            card(graph(chart_aov()),             mb="0"),
            card(graph(chart_customer_growth()), mb="0"),
        ], style={"display": "flex", "gap": "14px"}),
    ])


def page_sales():
    return html.Div([
        card(graph(chart_revenue_trend())),
        card(graph(chart_heatmap()), mb="0"),
    ])


def page_products(n=15):
    return html.Div([
        card(html.Div([
            html.Label("Show Top N Products:",
                       style={"color": MUTED, "fontSize": "13px",
                              "display": "block", "marginBottom": "10px"}),
            dcc.Slider(5, 25, 5, value=n, id="top-n-slider",
                       marks={i: {"label": str(i), "style": {"color": MUTED}}
                              for i in range(5, 26, 5)},
                       tooltip={"always_visible": False}),
        ])),
        card(dcc.Graph(id="product-bar-chart",
                       figure=chart_products(n),
                       config={"displayModeBar": False}), mb="0"),
    ])


def page_customers():
    return html.Div([
        card(graph(chart_rfm_donut_bar())),
        card(graph(chart_rfm_scatter()), mb="0"),
    ])


def page_geo():
    return html.Div([
        card(graph(chart_country_map())),
        card(graph(chart_country_bar()), mb="0"),
    ])


# ── App ───────────────────────────────────────────────────────────────────────
app = dash.Dash(
    __name__,
    title="E-Commerce Analytics | kashishkumari18",
    suppress_callback_exceptions=True,
    meta_tags=[
        {"name": "viewport",    "content": "width=device-width, initial-scale=1"},
        {"name": "description", "content": "Real-data e-commerce analytics dashboard"},
    ],
)

TAB_BASE = dict(
    backgroundColor=BG_DARK, color=MUTED,
    border="none", borderBottom=f"2px solid transparent",
    padding="12px 22px", fontFamily=FONT,
    fontWeight="500", fontSize="14px",
)
TAB_SEL = {**TAB_BASE, "color": BLUE, "borderBottom": f"2px solid {BLUE}"}

app.layout = html.Div([
    html.Link(
        href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
        rel="stylesheet",
    ),
    # ── Header ──
    html.Div([
        html.Div([
            html.Span("📈", style={"fontSize": "26px"}),
            html.Div([
                html.H1("E-Commerce Sales Analytics",
                        style={"margin": "0", "fontSize": "20px",
                               "fontWeight": "700", "color": TEXT}),
                html.P("Real data · UK Online Retailer · 2009-2011 · UCI ML Repository",
                       style={"margin": "0", "fontSize": "12px", "color": MUTED}),
            ]),
        ], style={"display": "flex", "alignItems": "center", "gap": "12px"}),
        html.Div([
            html.Span("by ", style={"color": MUTED, "fontSize": "13px"}),
            html.A("kashishkumari18",
                   href="https://github.com/kashishkumari18", target="_blank",
                   style={"color": BLUE, "textDecoration": "none",
                          "fontWeight": "600", "fontSize": "13px"}),
        ]),
    ], style={
        "background": BG_CARD, "borderBottom": f"1px solid {BORDER}",
        "padding": "14px 28px", "display": "flex",
        "justifyContent": "space-between", "alignItems": "center",
        "position": "sticky", "top": "0", "zIndex": "100",
    }),
    # ── Tabs ──
    dcc.Tabs(id="main-tabs", value="overview",
             style={"backgroundColor": BG_DARK,
                    "borderBottom": f"1px solid {BORDER}"},
             children=[
                 dcc.Tab(label="Overview",     value="overview",
                         style=TAB_BASE, selected_style=TAB_SEL),
                 dcc.Tab(label="Sales Trends", value="sales",
                         style=TAB_BASE, selected_style=TAB_SEL),
                 dcc.Tab(label="Products",     value="products",
                         style=TAB_BASE, selected_style=TAB_SEL),
                 dcc.Tab(label="Customers",    value="customers",
                         style=TAB_BASE, selected_style=TAB_SEL),
                 dcc.Tab(label="Geography",    value="geo",
                         style=TAB_BASE, selected_style=TAB_SEL),
             ]),
    # ── Content ──
    html.Div(id="tab-content", style={
        "padding": "24px 28px",
        "minHeight": "calc(100vh - 110px)",
        "backgroundColor": BG_DARK,
    }),
], style={"backgroundColor": BG_DARK, "fontFamily": FONT,
          "minHeight": "100vh", "color": TEXT})


# ── Callbacks ─────────────────────────────────────────────────────────────────
@app.callback(Output("tab-content", "children"), Input("main-tabs", "value"))
def render_tab(tab):
    if tab == "overview":  return page_overview()
    if tab == "sales":     return page_sales()
    if tab == "products":  return page_products()
    if tab == "customers": return page_customers()
    if tab == "geo":       return page_geo()
    return page_overview()


@app.callback(Output("product-bar-chart", "figure"),
              Input("top-n-slider", "value"))
def update_products(n):
    return chart_products(n or 15)


if __name__ == "__main__":
    print("\n[INFO] Starting E-Commerce Analytics Dashboard...")
    print("       Open: http://localhost:8050\n")
    app.run(debug=False, host="0.0.0.0", port=8050)
