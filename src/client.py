# src/client.py
from binance.exceptions import BinanceAPIException
import time
import logging

# Mock client bana rahe hain (fake Binance)
class MockClient:
    def __init__(self):
        self.testnet = True  # Mock mode
        logging.info("Mock Binance client initialized (no real API keys needed)")

    def get_system_status(self):
        return {"status": 0, "msg": "normal"}  # Fake success

    def futures_account(self):
        return {
            "totalWalletBalance": "10000.00",
            "availableBalance": "10000.00"
        }  # Fake balance

    def futures_exchange_info(self):
        return {
            "symbols": [
                {
                    "symbol": "BTCUSDT",
                    "status": "TRADING",
                    "maintMarginPercent": "2.5000",
                    "requiredMarginPercent": "5.0000",
                    "baseAsset": "BTC",
                    "quoteAsset": "USDT",
                    "pricePrecision": 2,
                    "quantityPrecision": 3,
                    "baseAssetPrecision": 8,
                    "quotePrecision": 8
                }
            ]
        }

    def futures_order(self, **params):
        # Fake order response
        time.sleep(1)  # Fake delay
        logging.info(f"Mock order placed: {params}")
        return {
            "orderId": 123456789,
            "symbol": params.get("symbol", "BTCUSDT"),
            "status": "FILLED",
            "clientOrderId": "mockOrder123",
            "executedQty": params.get("quantity", "0.001"),
            "origQty": params.get("quantity", "0.001"),
            "side": params.get("side", "BUY"),
            "type": params.get("type", "MARKET")
        }

    # Advanced orders ke liye bhi mock add kar sakte hain baad mein

def get_client():
    return MockClient()

def test_connection():
    try:
        client = get_client()
        status = client.get_system_status()
        account = client.futures_account()
        print("Mock Connection successful! (No real keys used)")
        print(f"Fake Account balance: {account['totalWalletBalance']} USDT")
        return True
    except Exception as e:
        print(f"Mock connection failed: {str(e)}")
        return False

if __name__ == "__main__":
    test_connection()