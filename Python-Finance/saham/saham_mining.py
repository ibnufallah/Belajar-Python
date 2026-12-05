import yfinance as yf
import matplotlib.pyplot as plt

# Daftar saham
tickers = ["INCO.JK", "NCKL.JK",   #nikel 
           "MDKA.JK", "AMMN.JK",   #emas + copper 
           "PTBA.JK", "ADRO.JK","ITMG.JK","BYAN.JK"]  #batubara
 
# Mengambil data harga mingguan tahun 2025
data = yf.download(
    tickers,
    start="2025-01-01",
    end="2026-01-01",
    interval="1d"
)

# Menggunakan harga penutupan
close_prices = data['Close']

# Plot line chart
plt.figure(figsize=(12, 6))

for ticker in tickers:
    plt.plot(close_prices[ticker], label=ticker.replace(".JK", ""))

plt.title("History Harga Saham Pertambangan (Harian) - Tahun 2025")
plt.xlabel("Tanggal")
plt.ylabel("Harga (IDR)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
