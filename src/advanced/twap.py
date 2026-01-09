# src/advanced/twap.py
import logging
import time
import threading

logger = logging.getLogger('binance_bot')

def place_twap_order(client, symbol, side, total_quantity, duration_minutes, slices=10):
    """
    TWAP Strategy:
    - Total quantity ko 'slices' parts mein divide karega
    - Har slice ko 'duration_minutes / slices' minute ke interval pe MARKET order se place karega
    """
    from validation import validate_symbol, validate_side, validate_quantity
    
    validate_symbol(client, symbol)
    side = validate_side(side)
    total_quantity = validate_quantity(total_quantity)
    
    if slices <= 0:
        slices = 10
    if duration_minutes <= 0:
        duration_minutes = 5  # Default 5 minutes
    
    slice_quantity = total_quantity / slices
    interval_seconds = (duration_minutes * 60) / slices
    
    logger.info(f"Starting TWAP: {side} {total_quantity} {symbol} over {duration_minutes} mins in {slices} slices")
    print(f"TWAP Started: {side} {total_quantity} {symbol}")
    print(f"   {slices} slices, each {slice_quantity:.6f}, every {interval_seconds:.1f} seconds")
    
    def execute_slices():
        executed = 0
        for i in range(slices):
            try:
                order = client.futures_order(
                    symbol=symbol,
                    side=side,
                    type='MARKET',
                    quantity=round(slice_quantity, 6)  # Binance precision ke liye round
                )
                executed += slice_quantity
                logger.info(f"TWAP slice {i+1}/{slices} executed | Order ID: {order['orderId']} | Qty: {slice_quantity:.6f}")
                print(f"   Slice {i+1}/{slices} DONE | Remaining: {total_quantity - executed:.6f}")
            except Exception as e:
                logger.error(f"TWAP slice {i+1} failed: {str(e)}")
                print(f"   Slice {i+1} FAILED: {str(e)}")
            
            if i < slices - 1:  # Last slice ke baad wait nahi
                time.sleep(interval_seconds)
        
        logger.info("TWAP completed successfully")
        print("TWAP COMPLETED!")

    # Background thread mein chalayenge taaki CLI block na ho
    thread = threading.Thread(target=execute_slices, daemon=True)
    thread.start()
    return thread