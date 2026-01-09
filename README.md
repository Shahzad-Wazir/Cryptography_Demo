# Shahzad Binance Futures Bot

CLI-based trading bot for Binance USDT-M Futures (Mock mode for testing).

## Setup
1. Python 3.9+ install karo
2. Virtual env: `python -m venv venv` → `source venv/bin/activate` (or Windows pe Scripts\activate)
3. `pip install -r requirements.txt`
4. (Real keys ke liye) .env file banao with BINANCE_API_KEY and BINANCE_API_SECRET from Binance Testnet

## Usage Examples
- Market: `python src/main.py BTCUSDT BUY MARKET 0.001`
- Limit: `python src/main.py BTCUSDT SELL LIMIT 0.001 --price 60000`
- Stop-Limit: `python src/main.py BTCUSDT SELL STOP_LIMIT 0.001 --stop_price 55000 --stop_limit_price 54900`
- OCO: `python src/main.py BTCUSDT SELL OCO 0.001 --price 65000 --stop_price 55000 --stop_limit_price 54900`
- TWAP: `python src/main.py BTCUSDT BUY TWAP 0.01 --duration 2 --slices 8`

Logs: bot.log mein sab record hota hai.