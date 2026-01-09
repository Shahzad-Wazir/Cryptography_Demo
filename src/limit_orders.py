# src/limit_orders.py
import logging
from validation import validate_symbol, validate_side, validate_quantity, validate_price

logger = logging.getLogger('binance_bot')

def place_limit_order(client, symbol, side, quantity, price):
    validate_symbol(client, symbol)
    side = validate_side(side)
    quantity = validate_quantity(quantity)
    price = validate_price(price)
    
    logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")
    
    try:
        order = client.futures_order(
            symbol=symbol,
            side=side,
            type='LIMIT',
            quantity=quantity,
            price=price,
            timeInForce='GTC'
        )
        logger.info(f"Limit order placed successfully | Order ID: {order['orderId']}")
        print(f"LIMIT ORDER SUCCESS | {side} {quantity} {symbol} @ {price} | Order ID: {order['orderId']}")
        return order
    except Exception as e:
        logger.error(f"Limit order failed: {str(e)}")
        print(f"Limit order failed: {str(e)}")
        return None