# src/advanced/oco.py
import logging

logger = logging.getLogger('binance_bot')

def place_oco_order(client, symbol, side, quantity, price, stop_price, stop_limit_price):
    """
    OCO Order (One Cancels the Other):
    - Ek LIMIT order (take-profit) @ price
    - Ek STOP_LIMIT order (stop-loss) @ stop_price → limit @ stop_limit_price
    Dono mein se ek fill hua toh dusra cancel ho jayega.
    """
    from validation import validate_symbol, validate_side, validate_quantity, validate_price
    
    validate_symbol(client, symbol)
    side = validate_side(side)  # Usually SELL for long position OCO
    quantity = validate_quantity(quantity)
    price = validate_price(price)                    # Take-profit price
    stop_price = validate_price(stop_price)          # Stop trigger price
    stop_limit_price = validate_price(stop_limit_price)  # Stop-limit price
    
    logger.info(f"Placing OCO order: {side} {quantity} {symbol} | TP: {price} | SL Trigger: {stop_price} | SL Limit: {stop_limit_price}")
    
    try:
        order = client.futures_order(
            symbol=symbol,
            side=side,
            type='OCO',
            quantity=quantity,
            price=price,                    # Limit sell (take-profit)
            stopPrice=stop_price,           # Stop price
            stopLimitPrice=stop_limit_price,  # Limit price after stop triggered
            stopLimitTimeInForce='GTC'
        )
        logger.info(f"OCO order placed successfully: Order List ID {order.get('orderListId', 'N/A')}")
        print(f"OCO ORDER SUCCESS | Order List ID: {order.get('orderListId', 'N/A')}")
        print(f"   Take-Profit @ {price} | Stop-Loss Trigger @ {stop_price} → Limit @ {stop_limit_price}")
        return order
    except Exception as e:
        logger.error(f"OCO order failed: {str(e)}")
        print(f"OCO order failed: {str(e)}")
        return None