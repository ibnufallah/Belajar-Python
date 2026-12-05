import yfinance as yf
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import datetime
import yagmail

# --- CONFIGURATION ---
EMAIL_SENDER = "your_email@gmail.com"
EMAIL_APP_PASSWORD = "your_app_password_here"  # NOT your Gmail password, use App Password
EMAIL_RECEIVER = "your_email@gmail.com"

tickers = ["BBNI.JK", "ASII.JK", "UNTR.JK", "BRIS.JK", "WIFI.JK"]
start_date = "2022-01-01"
end_date = datetime.date.today().strftime("%Y-%m-%d")

results = []

for ticker in tickers:
    print(f"Processing {ticker}...")
    data = yf.download(ticker, start=start_date, end=end_date, progress=False)

    # --- Create features ---
    data["Return"] = data["Close"].pct_change()
    data["MA5"] = data["Close"].rolling(5).mean()
    data["MA10"] = data["Close"].rolling(10).mean()
    data["MA20"] = data["Close"].rolling(20).mean()
    data["Vol_Avg5"] = data["Volume"].rolling(5).mean()
    data.dropna(inplace=True)

    # --- Target: +1% next day ---
    data["Target"] = (data["Return"].shift(-1) >= 0.015).astype(int)

    features = ["Return", "MA5", "MA10", "MA20", "Vol_Avg5"]
    X = data[features]
    y = data["Target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    acc = accuracy_score(y_test, model.predict(X_test))
    prob_up = model.predict_proba(X.iloc[-1:])[0][1]

    results.append({
        "Ticker": ticker,
        "Accuracy": round(acc * 100, 2),
        "Prob_Up≥1%": round(prob_up * 100, 2),
        "Decision": "BUY" if prob_up >= 0.6 else "HOLD"
    })

# --- Save results to Excel ---
df_results = pd.DataFrame(results)
output_file = f"stock_predictions_{datetime.date.today()}.xlsx"
df_results.to_excel(output_file, index=False)

# --- Send Email with attachment ---
subject = f"📈 Daily Stock Prediction Report – {datetime.date.today()}"
body = "Here is your daily stock prediction report.\n\nRegards,\nStock Predictor Bot 🤖"

try:
    yag = yagmail.SMTP(EMAIL_SENDER, EMAIL_APP_PASSWORD)
    yag.send(
        to=EMAIL_RECEIVER,
        subject=subject,
        contents=body,
        attachments=output_file
    )
    print(f"\n✅ Email sent successfully to {EMAIL_RECEIVER}")
except Exception as e:
    print(f"\n❌ Failed to send email: {e}")

print("\n=== Prediction Results ===")
print(df_results)
