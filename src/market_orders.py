# src/market_orders.py
import logging
from validation import validate_symbol, validate_side, validate_quantity

logger = logging.getLogger('binance_bot')

def place_market_order(client, symbol, side, quantity):
    validate_symbol(client, symbol)
    side = validate_side(side)
    quantity = validate_quantity(quantity)
    
    logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
    
    try:
        order = client.futures_order(
            symbol=symbol,
            side=side,
            type='MARKET',
            quantity=quantity
        )
        logger.info(f"Market order placed successfully | Order ID: {order['orderId']}")
        print(f"MARKET ORDER SUCCESS | {side} {quantity} {symbol} | Order ID: {order['orderId']}")
        return order
    except Exception as e:
        logger.error(f"Market order failed: {str(e)}")
        print(f"Market order failed: {str(e)}")
        return None