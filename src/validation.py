# src/validation.py
import logging
from binance.client import Client  # Real mein use hoga, mock mein bhi chalega

logger = logging.getLogger('binance_bot')

def validate_symbol(client, symbol):
    try:
        info = client.futures_exchange_info()
        symbols = [s['symbol'] for s in info['symbols']]
        if symbol not in symbols:
            raise ValueError(f"Invalid symbol: {symbol}. Available examples: BTCUSDT, ETHUSDT")
        return True
    except Exception as e:
        logger.error(f"Symbol validation failed: {str(e)}")
        raise ValueError(f"Symbol validation error: {symbol}")

def validate_side(side):
    side = side.upper()
    if side not in ['BUY', 'SELL']:
        raise ValueError("Side must be BUY or SELL")
    return side

def validate_order_type(order_type):
    order_type = order_type.upper()
    valid_types = ['MARKET', 'LIMIT', 'STOP', 'STOP_MARKET', 'STOP_LIMIT', 'OCO', 'TWAP']
    if order_type not in valid_types:
        raise ValueError(f"Invalid order type. Supported: {', '.join(valid_types)}")
    return order_type

def validate_quantity(quantity):
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError("Quantity must be greater than 0")
        return qty
    except ValueError:
        raise ValueError("Quantity must be a valid number")

def validate_price(price_str):
    if price_str is None:
        return None
    try:
        price = float(price_str)
        if price <= 0:
            raise ValueError("Price must be greater than 0")
        return price
    except ValueError:
        raise ValueError("Price must be a valid number")