import yfinance as yf
import matplotlib.pyplot as plt

# Daftar saham
tickers = ["BBCA.JK", "BBNI.JK", "BBRI.JK", "BMRI.JK", "BRIS.JK"]

# Mengambil data harga mingguan tahun 2025
data = yf.download(
    tickers,
    start="2025-01-01",
    end="2026-01-01",
    interval="1wk"
)

# Menggunakan harga penutupan
close_prices = data['Close']

# Plot line chart
plt.figure(figsize=(12, 6))

for ticker in tickers:
    plt.plot(close_prices[ticker], label=ticker.replace(".JK", ""))

plt.title("History Harga Saham Perbankan (Mingguan) - Tahun 2025")
plt.xlabel("Tanggal")
plt.ylabel("Harga (IDR)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
