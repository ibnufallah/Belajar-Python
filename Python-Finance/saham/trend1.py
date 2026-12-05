# contoh script Python

import yfinance as yf
import matplotlib.pyplot as plt
import pandas as pd

# set konfigurasi agar grafik tampil rapi
# plt.style.use('seaborn')  -- versi lama
plt.style.use('seaborn-v0_8')
plt.rcParams['figure.figsize'] = (12, 6)

# ticker saham BBNI (Indonesia) — jika Yahoo Finance menyediakan, 
# bisa saja simbolnya "BBNI.JK" atau hanya "BBNI". Cek terlebih dahulu.
ticker_symbol = "BBNI.JK"  # atau "BBNI"

# unduh data historis
df = yf.download(
    ticker_symbol,
    start="2025-10-01",
    end="2025-11-03",
    interval="1d",  # harian
    auto_adjust=False  # kita ingin harga asli Open/Close
)

# tampilkan beberapa baris awal
print(df.head())

# buat indikator: misalnya moving average 10 hari berdasarkan Close
df['MA10'] = df['Close'].rolling(window=10).mean()

# plotting
plt.figure()
plt.plot(df.index, df['Close'], label='Close Price', color='blue')
plt.plot(df.index, df['Open'], label='Open Price', color='orange')
plt.plot(df.index, df['MA10'], label='MA10 (Close)', color='green', linestyle='--')

plt.title(f"{ticker_symbol} Harga Saham {df.index.min().date()} hingga {df.index.max().date()}")
plt.xlabel("Tanggal")
plt.ylabel("Harga (IDR)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
