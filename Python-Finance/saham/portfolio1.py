import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# --- Data saham dalam portofolio ---
portfolio = [
    {"Code": "BBNI.JK", "Qty": 55, "AvgPrice": 4368.28},
    {"Code": "ASII.JK", "Qty": 20, "AvgPrice": 6261.88}
]

# --- Ambil data terbaru dari Yahoo Finance ---
for stock in portfolio:
    ticker = yf.Ticker(stock["Code"])
    data = ticker.history(period="7d", interval="1d")  # ambil 7 hari terakhir
    stock["History"] = data
    stock["LastPrice"] = float(data["Close"].iloc[-1])
    stock["MValue"] = stock["Qty"] * stock["LastPrice"]
    stock["GainLoss"] = (stock["LastPrice"] - stock["AvgPrice"]) * stock["Qty"]
    stock["%GainLoss"] = ((stock["LastPrice"] / stock["AvgPrice"]) - 1) * 100

# --- Buat DataFrame utama ---
df = pd.DataFrame(portfolio)
df = df[["Code", "Qty", "MValue", "GainLoss", "%GainLoss", "LastPrice", "AvgPrice"]]

# --- Hitung total portofolio ---
total_value = df["MValue"].sum()
total_gain = df["GainLoss"].sum()
total_gain_pct = (total_gain / (total_value - total_gain)) * 100

# --- Format tampilan tabel ---
df_fmt = df.copy()
df_fmt["MValue"] = df_fmt["MValue"].map("{:,.0f}".format)
df_fmt["GainLoss"] = df_fmt["GainLoss"].map("{:,.0f}".format)
df_fmt["%GainLoss"] = df_fmt["%GainLoss"].map("{:.2f}".format)
df_fmt["LastPrice"] = df_fmt["LastPrice"].map("{:,.0f}".format)
df_fmt["AvgPrice"] = df_fmt["AvgPrice"].map("{:,.2f}".format)

# --- Buat layout dengan 3 bagian (tabel, pie, dan line chart) ---
fig = make_subplots(
    rows=2, cols=2,
    specs=[
        [{"type": "table"}, {"type": "pie"}],
        [{"type": "scatter", "colspan": 2}, None]
    ],
    column_widths=[0.6, 0.4],
    row_heights=[0.5, 0.5],
    subplot_titles=("📊 Portofolio Saham", "📈 Komposisi Saham", "📉 Tren Harga 7 Hari Terakhir")
)

# --- Tabel portofolio ---
fig.add_trace(go.Table(
    header=dict(
        values=["No", "Code", "Qty", "M.Value", "POTG/L", "%POTG/L", "Last Price", "Avg Price"],
        fill_color='#1f1f2e',
        font=dict(color='white', size=14),
        align='center'
    ),
    cells=dict(
        values=[
            list(range(1, len(df_fmt) + 1)),
            df_fmt["Code"], df_fmt["Qty"], df_fmt["MValue"],
            df_fmt["GainLoss"], df_fmt["%GainLoss"],
            df_fmt["LastPrice"], df_fmt["AvgPrice"]
        ],
        fill_color=[['#101020', '#151530'] * (len(df_fmt)//2 + 1)],
        font=dict(color='white', size=13),
        align='center',
        height=30
    )
), row=1, col=1)

# --- Pie chart komposisi saham ---
fig.add_trace(go.Pie(
    labels=df["Code"],
    values=df["MValue"],
    textinfo='label+percent',
    textfont=dict(size=14),
    hoverinfo='label+value+percent',
    marker=dict(line=dict(color='#0d0d1a', width=2))
), row=1, col=2)

# --- Line chart harga per saham (7 hari terakhir) ---
for stock in portfolio:
    hist = stock["History"]
    fig.add_trace(go.Scatter(
        x=hist.index,
        y=hist["Close"],
        mode='lines+markers',
        name=stock["Code"].replace(".JK", ""),
        line=dict(width=2)
    ), row=2, col=1)

# --- Layout & style global ---
fig.update_layout(
    title=f"💼 Total Portfolio: Rp {total_value:,.0f} | Gain: Rp {total_gain:,.0f} ({total_gain_pct:.2f}%)",
    title_font=dict(color='white', size=20),
    paper_bgcolor='#0d0d1a',
    plot_bgcolor='#0d0d1a',
    font=dict(color='white'),
    showlegend=True,
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    margin=dict(l=20, r=20, t=80, b=40)
)

fig.show()
