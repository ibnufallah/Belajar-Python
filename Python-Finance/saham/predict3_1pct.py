import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import TimeSeriesSplit
from imblearn.over_sampling import RandomOverSampler
import ta
from datetime import datetime

# ---------- CONFIG ----------
TICKERS = ["BBCA.JK", "BBRI.JK", "BBNI.JK", "BMRI.JK", "TLKM.JK", "ICBP.JK", "UNVR.JK"]
PERIOD = "3y"
THRESHOLD = 0.01   # naik > 1% besok

# ---------- DATA FETCH ----------
def fetch_data(ticker, period=PERIOD):
    t = yf.Ticker(ticker)
    df = t.history(period=period)
    info = t.info
    if df.empty:
        return None
    df['ticker'] = ticker
    # add fundamentals (snapshot)
    df['marketCap'] = info.get('marketCap', np.nan)
    df['trailingPE'] = info.get('trailingPE', np.nan)
    df['priceToBook'] = info.get('priceToBook', np.nan)
    df['debtToEquity'] = info.get('debtToEquity', np.nan)
    df['trailingEPS'] = info.get('trailingEps', np.nan)
    return df

# ---------- FEATURE ENGINEERING ----------
def add_features(df):
    df = df.copy()
    df['return_1d'] = df['Close'].pct_change(1)
    df['return_3d'] = df['Close'].pct_change(3)
    df['sma_5'] = df['Close'].rolling(5).mean()
    df['sma_10'] = df['Close'].rolling(10).mean()
    df['sma_ratio'] = df['sma_5'] / df['sma_10']
    df['vol_20'] = df['return_1d'].rolling(20).std()
    df['rsi_14'] = ta.momentum.rsi(df['Close'], window=14)
    df['atr'] = ta.volatility.average_true_range(df['High'], df['Low'], df['Close'], window=14)
    df = df.dropna()
    return df

def add_target(df, threshold=THRESHOLD):
    df['next_close'] = df['Close'].shift(-1)
    df['next_ret'] = df['next_close'] / df['Close'] - 1
    df['target'] = (df['next_ret'] > threshold).astype(int)
    df = df.dropna(subset=['target'])
    return df

# ---------- MODEL TRAIN ----------
def train_model(df, feature_cols):
    X = df[feature_cols].fillna(df[feature_cols].median())
    y = df['target']
    ros = RandomOverSampler(random_state=42)
    Xr, yr = ros.fit_resample(X, y)
    model = RandomForestClassifier(n_estimators=300, random_state=42, n_jobs=-1)
    model.fit(Xr, yr)
    return model

# ---------- MAIN ----------
all_data = []
for t in TICKERS:
    print(f"Ambil data {t} ...")
    df = fetch_data(t)
    if df is None:
        continue
    df = add_features(df)
    df = add_target(df)
    all_data.append(df)

# gabungkan semua saham jadi satu dataset
data = pd.concat(all_data, axis=0)
feature_cols = ['return_1d','return_3d','sma_ratio','vol_20','rsi_14','atr',
                'marketCap','trailingPE','priceToBook','debtToEquity','trailingEPS']
data = data.dropna(subset=feature_cols, how='all').fillna(method='ffill').fillna(method='bfill')

print("Jumlah total data:", len(data))

model = train_model(data, feature_cols)

# ---------- PREDIKSI HARI TERAKHIR ----------
predictions = []
for t in TICKERS:
    df = fetch_data(t)
    if df is None or len(df) < 20:
        continue
    df = add_features(df)
    latest = df.iloc[-1:]
    latest = latest.fillna(method='ffill').fillna(method='bfill')
    X = latest[feature_cols].fillna(latest[feature_cols].median())
    print("Latest shape:", latest.shape)
    print("Latest columns:", latest.columns.tolist())
    print("X shape:", X.shape)
    print(X.head())

    prob = model.predict_proba(X)[:,1][0]
    predictions.append({
        "ticker": t,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "close": float(latest['Close']),
        "predicted_prob_up>1%": round(prob, 3)
    })

pred_df = pd.DataFrame(predictions)
pred_df.sort_values("predicted_prob_up>1%", ascending=False, inplace=True)
print(pred_df)

pred_df.to_csv("prediksi_saham.csv", index=False)
print("\n✅ File hasil disimpan: prediksi_saham.csv")