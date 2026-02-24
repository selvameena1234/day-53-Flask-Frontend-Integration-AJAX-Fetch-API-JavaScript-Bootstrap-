from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)
app.secret_key = "your_secret_key"

ALPHA_VANTAGE_API_KEY = "YOUR_API_KEY"  # Get free key from https://www.alphavantage.co/

@app.route('/')
def index():
    return render_template('index.html')

# Fetch stock data
@app.route('/stock/<symbol>')
def get_stock(symbol):
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval=5min&apikey={ALPHA_VANTAGE_API_KEY}"
    response = requests.get(url)
    data = response.json()

    if "Time Series (5min)" not in data:
        return jsonify({"error": "Invalid symbol or API limit reached"}), 400

    time_series = data["Time Series (5min)"]
    stock_data = [{"time": t, "price": float(info["1. open"])} for t, info in sorted(time_series.items())]
    latest_price = stock_data[-1]["price"] if stock_data else None

    return jsonify({"symbol": symbol.upper(), "latest_price": latest_price, "history": stock_data})

if __name__ == "__main__":
    app.run(debug=True)