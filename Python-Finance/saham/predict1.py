import yfinance as yf
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

# --- STEP 1: Fetch data ---
# ticker = "BBNI.JK"   # Example: Bank Negara Indonesia (IDX)
# ticker = "CDIA.JK"   # Example: Bank Negara Indonesia (IDX)
ticker = "ANTM.JK"   # Example: Bank Negara Indonesia (IDX)

data = yf.download(ticker, start="2023-01-01", end="2025-11-12")

# --- STEP 2: Create features ---
data["Return"] = data["Close"].pct_change()
data["MA5"] = data["Close"].rolling(5).mean()
data["MA10"] = data["Close"].rolling(10).mean()
data["MA20"] = data["Close"].rolling(20).mean()
data["Vol_Avg5"] = data["Volume"].rolling(5).mean()

# Drop NaN values
data = data.dropna()

# --- STEP 3: Define target ---
data["Target"] = (data["Return"].shift(-1) >= 0.01).astype(int)

# --- STEP 4: Prepare dataset ---
features = ["Return", "MA5", "MA10", "MA20", "Vol_Avg5"]
X = data[features]
y = data["Target"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

# --- STEP 5: Train model ---
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# --- STEP 6: Evaluate ---
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# --- STEP 7: Predict next day ---
last_data = data[features].iloc[-1:].values
prob_up = model.predict_proba(last_data)[0][1]
print(f"Probability that {ticker} will increase ≥ 1% tomorrow: {prob_up:.2%}")

