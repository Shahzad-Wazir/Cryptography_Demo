# src/advanced/grid_strategy.py
import logging
import time

logger = logging.getLogger('binance_bot')

def place_grid_orders(client, symbol, lower_price, upper_price, grid_levels=5, quantity_per_grid=0.001):
    """
    Simple Grid Strategy (Neutral):
    - lower_price se upper_price tak grid_levels number ke grids banata hai
    - Har level pe BUY limit order (lower prices pe) aur SELL limit order (higher prices pe)
    - Example: BTCUSDT, lower=50000, upper=60000, grids=5 → interval calculate karega
    """
    from validation import validate_symbol, validate_quantity, validate_price
    
    validate_symbol(client, symbol)
    lower_price = validate_price(lower_price)
    upper_price = validate_price(upper_price)
    if lower_price >= upper_price:
        raise ValueError("Lower price must be less than upper price")
    
    quantity_per_grid = validate_quantity(quantity_per_grid)
    grid_levels = int(grid_levels)
    if grid_levels < 2:
        raise ValueError("Grid levels must be at least 2")
    
    interval = (upper_price - lower_price) / (grid_levels - 1)
    
    logger.info(f"Starting GRID strategy on {symbol}: {lower_price} to {upper_price}, {grid_levels} levels, qty per grid: {quantity_per_grid}")
    print(f"GRID STRATEGY STARTED | {symbol} | Range: {lower_price}-{upper_price} | Levels: {grid_levels}")
    
    placed_orders = []
    
    for i in range(grid_levels):
        price = round(lower_price + i * interval, 2)  # Binance price precision ke liye round
        
        # Buy order below mid (or all buy in long grid – neutral ke liye alternate)
        if i % 2 == 0:
            try:
                order = client.futures_order(
                    symbol=symbol,
                    side='BUY',
                    type='LIMIT',
                    quantity=quantity_per_grid,
                    price=price,
                    timeInForce='GTC'
                )
                logger.info(f"Grid BUY order placed @ {price} | Order ID: {order['orderId']}")
                print(f"   BUY grid @ {price} | ID: {order['orderId']}")
                placed_orders.append(order)
            except Exception as e:
                logger.error(f"Grid BUY failed @ {price}: {str(e)}")
        
        # Sell order
        else:
            try:
                order = client.futures_order(
                    symbol=symbol,
                    side='SELL',
                    type='LIMIT',
                    quantity=quantity_per_grid,
                    price=price,
                    timeInForce='GTC'
                )
                logger.info(f"Grid SELL order placed @ {price} | Order ID: {order['orderId']}")
                print(f"   SELL grid @ {price} | ID: {order['orderId']}")
                placed_orders.append(order)
            except Exception as e:
                logger.error(f"Grid SELL failed @ {price}: {str(e)}")
    
    logger.info("Grid strategy orders placement complete")
    print("GRID ORDERS PLACED SUCCESSFULLY!")
    return placed_orders