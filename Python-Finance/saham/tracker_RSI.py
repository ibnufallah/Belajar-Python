import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import time

st.set_page_config(page_title="UVCR Quick Trade Tracker", layout="centered")

st.title("📊 UVCR Quick Trade Tracker — v3 (RSI + Alerts)")

# --- Input Section ---
ticker = st.text_input("Kode saham (IDX)", "UVCR.JK")
harga_beli = st.number_input("Harga Beli", min_value=1.0, value=129.0)
persen_target = st.slider("Target Profit (%)", 1, 10, 5)
persen_stop = st.slider("Trailing Stop (%)", 1, 10, 3)
refresh_time = st.slider("Refresh Data Tiap (detik)", 10, 300, 60)

st.info("💡 Gunakan '.JK' untuk saham Indonesia, contoh: UVCR.JK, ASII.JK, BBNI.JK")

# --- Download data harga ---
@st.cache_data(ttl=300)
def get_data(ticker):
    data = yf.download(ticker, period="3mo", interval="1d")
    if not data.empty:
        delta = data["Close"].diff()
        gain = delta.clip(lower=0)
        loss = -delta.clip(upper=0)
        avg_gain = gain.rolling(14).mean()
        avg_loss = loss.rolling(14).mean()
        rs = avg_gain / avg_loss
        data["RSI"] = 100 - (100 / (1 + rs))
    return data

placeholder = st.empty()

while True:
    with placeholder.container():
        data = get_data(ticker)

        if not data.empty:
            # pastikan hanya ambil nilai terakhir (float)
            harga_terakhir = float(data["Close"].iloc[-1])
            target = harga_beli * (1 + persen_target / 100)
            stop = harga_beli * (1 - persen_stop / 100)
            perubahan = ((harga_terakhir - harga_beli) / harga_beli) * 100
            rsi = float(data["RSI"].iloc[-1])

            # --- Status & Notifikasi ---
            if harga_terakhir >= target:
                status = "🚀 SELL (Target Hit)"
                warna = "green"
                st.success(f"🎉 TARGET PROFIT tercapai di {harga_terakhir:.2f}!")
            elif harga_terakhir <= stop:
                status = "❌ CUT LOSS"
                warna = "red"
                st.error(f"⚠️ Harga turun ke {harga_terakhir:.2f}, segera evaluasi posisi!")
            elif rsi > 70:
                status = "⚠️ Overbought — Hindari Entry"
                warna = "orange"
                st.warning("⚠️ RSI tinggi (>70), potensi koreksi besar.")
            elif rsi < 40:
                status = "🟢 BUY Opportunity"
                warna = "blue"
                st.info("🟢 RSI rendah (<40), potensi rebound jangka pendek.")
            else:
                status = "🕓 HOLD"
                warna = "gray"

            # --- Tampilkan metrik ---
            col1, col2, col3 = st.columns(3)
            col1.metric("Harga Terakhir", f"{harga_terakhir:.2f}")
            col2.metric("Perubahan (%)", f"{perubahan:.2f}%")
            col3.metric("RSI (14)", f"{rsi:.2f}")

            st.markdown(f"### Status: <span style='color:{warna}'>{status}</span>", unsafe_allow_html=True)
            st.info(f"🎯 Target: {target:.2f} | 🔻 Trailing Stop: {stop:.2f}")

            # --- Chart Harga ---
            st.subheader("Grafik Harga")
            st.line_chart(data["Close"])

            # --- Chart RSI ---
            st.subheader("Grafik RSI (14)")
            st.line_chart(data["RSI"])
        else:
            st.warning("Data tidak ditemukan. Periksa kode saham atau koneksi internet.")

    time.sleep(refresh_time)
    st.rerun()
