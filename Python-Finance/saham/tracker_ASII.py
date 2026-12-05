import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np

st.set_page_config(page_title="ASII Trade Tracker", layout="centered")
st.title("📈 ASII Trade Tracker – Astra International Tbk")

# --- Parameter awal ---
ticker = "ASII.JK"
harga_beli = st.number_input("Harga Beli (Rp)", value=6300.0, min_value=1.0)
lot = st.number_input("Jumlah Lot", value=20, min_value=1)
target_pct = st.slider("Target Profit (%)", 1, 10, 5)
stop_pct = st.slider("Stop Loss (%)", 1, 10, 3)

# --- Ambil data harga dari Yahoo Finance ---
data = yf.download(ticker, period="6mo", interval="1d")

# --- Hitung RSI ---
delta = data["Close"].diff()
gain = delta.clip(lower=0)
loss = -delta.clip(upper=0)
avg_gain = gain.rolling(14).mean()
avg_loss = loss.rolling(14).mean()
rs = avg_gain / avg_loss
data["RSI"] = 100 - (100 / (1 + rs))

# --- Data terakhir ---
close = data["Close"].iloc[-1]
target = harga_beli * (1 + target_pct / 100)
stop = harga_beli * (1 - stop_pct / 100)
gain_pct = ((close - harga_beli) / harga_beli) * 100

# --- Status Otomatis ---
if close >= target:
    status = "🚀 SELL (Target Hit)"
    warna = "green"
elif close <= stop:
    status = "❌ CUT LOSS"
    warna = "red"
elif data["RSI"].iloc[-1] < 40:
    status = "🟢 BUY Opportunity"
    warna = "blue"
elif data["RSI"].iloc[-1] > 70:
    status = "⚠️ Overbought – Hati-hati"
    warna = "orange"
else:
    status = "🕓 HOLD"
    warna = "gray"

# --- Tampilkan metrik ---
col1, col2, col3 = st.columns(3)
col1.metric("Harga Terakhir", f"{close:.0f}")
col2.metric("Gain/Loss (%)", f"{gain_pct:.2f}%")
col3.metric("RSI (14)", f"{data['RSI'].iloc[-1]:.2f}")

st.markdown(f"### Status: <span style='color:{warna}'>{status}</span>", unsafe_allow_html=True)
st.line_chart(data["Close"])
st.line_chart(data["RSI"])

total_investasi = harga_beli * lot * 100
total_nilai = close * lot * 100
selisih = total_nilai - total_investasi

st.info(f"💰 Nilai Investasi Awal: Rp {total_investasi:,.0f}")
st.info(f"📈 Nilai Sekarang: Rp {total_nilai:,.0f} (selisih: Rp {selisih:,.0f})")
