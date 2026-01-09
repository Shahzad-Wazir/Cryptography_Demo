# src/advanced/stop_limit.py
import logging

logger = logging.getLogger('binance_bot')

def place_stop_limit_order(client, symbol, side, quantity, stop_price, limit_price):
    """
    Stop-Limit Order:
    - Jab price 'stop_price' ko hit karega, tab ek LIMIT order place hoga 'limit_price' pe.
    """
    from validation import validate_symbol, validate_side, validate_quantity, validate_price
    
    validate_symbol(client, symbol)
    side = validate_side(side)
    quantity = validate_quantity(quantity)
    stop_price = validate_price(stop_price)
    limit_price = validate_price(limit_price)
    
    logger.info(f"Placing STOP_LIMIT order: {side} {quantity} {symbol} | Stop: {stop_price} | Limit: {limit_price}")
    
    try:
        order = client.futures_order(
            symbol=symbol,
            side=side,
            type='STOP',
            quantity=quantity,
            stopPrice=stop_price,       # Jab ye price hit hoga
            price=limit_price,          # Limit price jo execute hoga
            timeInForce='GTC'
        )
        logger.info(f"Stop-Limit order placed successfully: Order ID {order['orderId']}")
        print(f"STOP_LIMIT ORDER SUCCESS | Order ID: {order['orderId']}")
        print(f"   Trigger when price hits {stop_price}, then LIMIT @ {limit_price}")
        return order
    except Exception as e:
        logger.error(f"Stop-Limit order failed: {str(e)}")
        print(f"Stop-Limit order failed: {str(e)}")
        return None