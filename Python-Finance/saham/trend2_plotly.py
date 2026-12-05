import yfinance as yf
import plotly.graph_objects as go

# Unduh data saham BBNI
ticker_symbol = "BBNI.JK"
df = yf.download(
    ticker_symbol,
    start="2025-01-01",
    end="2025-11-03",
    interval="1d"
)

# Hitung Moving Average 10 hari
df["MA10"] = df["Close"].rolling(window=10).mean()

# Buat figure Plotly
fig = go.Figure()

# Garis harga Close
fig.add_trace(go.Scatter(
    x=df.index,
    y=df["Close"],
    mode="lines+markers",
    name="Close",
    line=dict(color='blue', width=2),
    hovertemplate="Tanggal: %{x|%d-%b-%Y}<br>Close: %{y:.2f} IDR<extra></extra>"
))

# Garis harga Open
fig.add_trace(go.Scatter(
    x=df.index,
    y=df["Open"],
    mode="lines+markers",
    name="Open",
    line=dict(color='orange', width=2),
    hovertemplate="Tanggal: %{x|%d-%b-%Y}<br>Open: %{y:.2f} IDR<extra></extra>"
))

# Garis Moving Average
fig.add_trace(go.Scatter(
    x=df.index,
    y=df["MA10"],
    mode="lines",
    name="MA10",
    line=dict(color='green', dash='dot'),
    hovertemplate="MA10: %{y:.2f} IDR<extra></extra>"
))

# Layout chart
fig.update_layout(
    title=f"Tren Harga Saham {ticker_symbol} (1 Okt 2025 - 3 Nov 2025)",
    xaxis_title="Tanggal",
    yaxis_title="Harga (IDR)",
    hovermode="x unified",
    template="plotly_white",
    legend=dict(x=0, y=1.1, orientation="h"),
)

fig.show()
