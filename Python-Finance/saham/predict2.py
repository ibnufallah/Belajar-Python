import yfinance as yf
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import datetime

# --- STEP 1: Define stocks and date range ---
tickers = ["BBNI.JK", "BBCA.JK", "TLKM.JK", "MAPI.JK", "UNVR.JK"]
start_date = "2022-01-01"
end_date = datetime.date.today().strftime("%Y-%m-%d")

results = []

# --- STEP 2: Loop over each stock ---
for ticker in tickers:
    print(f"Processing {ticker}...")
    data = yf.download(ticker, start=start_date, end=end_date)

    # --- STEP 3: Create features ---
    data["Return"] = data["Close"].pct_change()
    data["MA5"] = data["Close"].rolling(5).mean()
    data["MA10"] = data["Close"].rolling(10).mean()
    data["MA20"] = data["Close"].rolling(20).mean()
    data["Vol_Avg5"] = data["Volume"].rolling(5).mean()
    data = data.dropna()

    # --- STEP 4: Define target ---
    data["Target"] = (data["Return"].shift(-1) >= 0.01).astype(int)

    # --- STEP 5: Split data ---
    features = ["Return", "MA5", "MA10", "MA20", "Vol_Avg5"]
    X = data[features]
    y = data["Target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    # --- STEP 6: Train model ---
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # --- STEP 7: Evaluate accuracy ---
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    # --- STEP 8: Predict next-day probability ---
    last_data = data[features].iloc[-1:].values
    prob_up = model.predict_proba(last_data)[0][1]

    # --- STEP 9: Save result ---
    results.append({
        "Ticker": ticker,
        "Accuracy": round(acc * 100, 2),
        "Prob_Up≥1%": round(prob_up * 100, 2),
        "Decision": "BUY" if prob_up >= 0.6 else "HOLD"
    })

# --- STEP 10: Export to Excel ---
df_results = pd.DataFrame(results)
output_file = f"stock_predictions_{datetime.date.today()}.xlsx"
df_results.to_excel(output_file, index=False)

print("\n=== Prediction Results ===")
print(df_results)
print(f"\nSaved to file: {output_file}")
