import yfinance as yf
import plotly.graph_objs as go

# Daftar saham
tickers = ["BBCA.JK", "BBNI.JK", "BBRI.JK", "BMRI.JK", "BRIS.JK"]

# Ambil data harian tahun 2025
data = yf.download(
    tickers,
    start="2025-01-01",
    end="2026-01-01",
    interval="1d"
)

# Menggunakan harga penutupan
close_prices = data['Close']

# Buat figure interaktif
fig = go.Figure()

for ticker in tickers:
    fig.add_trace(go.Scatter(
        x = close_prices.index,
        y = close_prices[ticker],
        mode = "lines",
        name = ticker.replace(".JK", ""),
        hovertemplate = (
            "<b>%{text}</b><br>" +
            "Tanggal: %{x}<br>" +
            "Harga: %{y:,.0f}<br><extra></extra>"
        ),
        text = ticker.replace(".JK", "")
    ))

fig.update_layout(
    title="History Harga Saham Perbankan (Harian) - Tahun 2025",
    xaxis_title="Tanggal",
    yaxis_title="Harga (IDR)",
    hovermode="x unified",
    legend_title="Saham",
    template="plotly_white",
    height=600
)

fig.show()
