import streamlit as st
import yfinance as yf
import pandas as pd
import datetime

st.set_page_config(page_title="UVCR Quick Trade Tracker", layout="centered")

st.title("📈 UVCR Quick Trade Tracker (1–2 Day Strategy)")

# Input section
ticker = st.text_input("Kode saham (IDX)", "UVCR.JK")
harga_beli = st.number_input("Harga Beli", min_value=1.0, value=129.0)
persen_target = st.slider("Target Profit (%)", 1, 10, 5)
persen_stop = st.slider("Trailing Stop (%)", 1, 10, 3)

# Get data
data = yf.download(ticker, period="5d", interval="1h")
if not data.empty:
    harga_terakhir = data["Close"][-1]
    target = harga_beli * (1 + persen_target / 100)
    stop = harga_beli * (1 - persen_stop / 100)
    perubahan = ((harga_terakhir - harga_beli) / harga_beli) * 100

    # Status logic
    if harga_terakhir >= target:
        status = "🚀 SELL (Target Hit)"
        warna = "green"
    elif harga_terakhir <= stop:
        status = "❌ CUT LOSS"
        warna = "red"
    else:
        status = "🕓 HOLD"
        warna = "orange"

    st.metric("Harga Terakhir", f"{harga_terakhir:.2f}")
    st.metric("Perubahan (%)", f"{perubahan:.2f}%")
    st.markdown(f"### Status: <span style='color:{warna}'>{status}</span>", unsafe_allow_html=True)

    # Chart
    st.line_chart(data["Close"])

else:
    st.warning("Data tidak ditemukan, periksa kode saham atau koneksi internet.")

# Footer
st.caption("Strategi harian 1–2 hari. Hindari posisi besar di saham volatil seperti UVCR.")
