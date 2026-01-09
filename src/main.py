# src/main.py
import argparse
import logging
from client import get_client, test_connection
from validation import validate_order_type
from logger import setup_logger

# Core Orders
from market_orders import place_market_order
from limit_orders import place_limit_order

# Advanced Orders
from advanced.stop_limit import place_stop_limit_order
from advanced.oco import place_oco_order
from advanced.twap import place_twap_order
from advanced.grid_strategy import place_grid_orders

# Logger setup
logger = setup_logger()

def main():
    parser = argparse.ArgumentParser(
        description="Shahzad's Binance USDT-M Futures Trading Bot (CLI-Based)"
    )
    
    # Common arguments
    parser.add_argument('symbol', type=str, help='Trading symbol e.g., BTCUSDT')
    parser.add_argument('side', type=str, nargs='?', default=None, help='BUY or SELL (optional for GRID)')
    parser.add_argument('order_type', type=str, help='Order type: MARKET, LIMIT, STOP_LIMIT, OCO, TWAP, GRID')
    parser.add_argument('quantity', type=str, nargs='?', default=None, help='Quantity (optional for GRID)')
    
    # Optional arguments for various order types
    parser.add_argument('--price', type=str, default=None, help='Price for LIMIT or Take-Profit in OCO')
    parser.add_argument('--stop_price', type=str, default=None, help='Stop trigger price for STOP_LIMIT/OCO')
    parser.add_argument('--stop_limit_price', type=str, default=None, help='Limit price after stop trigger (STOP_LIMIT/OCO)')
    parser.add_argument('--duration', type=int, default=5, help='TWAP duration in minutes (default: 5)')
    parser.add_argument('--slices', type=int, default=10, help='Number of slices for TWAP (default: 10)')
    parser.add_argument('--lower_price', type=str, default=None, help='Lower price for GRID strategy')
    parser.add_argument('--upper_price', type=str, default=None, help='Upper price for GRID strategy')
    parser.add_argument('--grid_levels', type=int, default=5, help='Number of grid levels (default: 5)')
    parser.add_argument('--grid_quantity', type=str, default='0.001', help='Quantity per grid order (default: 0.001)')

    args = parser.parse_args()

    # Connection test
    if not test_connection():
        print("Connection test failed. Exiting.")
        return

    client = get_client()
    
    order_type = args.order_type.upper()
    validate_order_type(order_type)  # Will raise error if invalid

    logger.info(f"Executing command: {' '.join(sys.argv)}")

    try:
        if order_type == 'MARKET':
            if not args.side or not args.quantity:
                print("Usage: python src/main.py <symbol> <side> MARKET <quantity>")
                return
            place_market_order(client, args.symbol, args.side, args.quantity)

        elif order_type == 'LIMIT':
            if not args.side or not args.quantity or not args.price:
                print("Usage: python src/main.py <symbol> <side> LIMIT <quantity> --price <price>")
                return
            place_limit_order(client, args.symbol, args.side, args.quantity, args.price)

        elif order_type == 'STOP_LIMIT':
            if not args.side or not args.quantity or not args.stop_price or not args.stop_limit_price:
                print("Usage: python src/main.py <symbol> <side> STOP_LIMIT <quantity> --stop_price <price> --stop_limit_price <price>")
                return
            place_stop_limit_order(client, args.symbol, args.side, args.quantity, args.stop_price, args.stop_limit_price)

        elif order_type == 'OCO':
            if not args.side or not args.quantity or not args.price or not args.stop_price or not args.stop_limit_price:
                print("Usage: python src/main.py <symbol> <side> OCO <quantity> --price <TP> --stop_price <SL> --stop_limit_price <SL_limit>")
                return
            place_oco_order(client, args.symbol, args.side, args.quantity, args.price, args.stop_price, args.stop_limit_price)

        elif order_type == 'TWAP':
            if not args.side or not args.quantity:
                print("Usage: python src/main.py <symbol> <side> TWAP <quantity> [--duration <mins>] [--slices <n>]")
                return
            place_twap_order(client, args.symbol, args.side, args.quantity, args.duration, args.slices)

        elif order_type == 'GRID':
            if not args.lower_price or not args.upper_price:
                print("Usage: python src/main.py <symbol> GRID --lower_price <price> --upper_price <price> [--grid_levels <n>] [--grid_quantity <qty>]")
                return
            place_grid_orders(
                client, args.symbol,
                float(args.lower_price),
                float(args.upper_price),
                args.grid_levels,
                args.grid_quantity
            )

        else:
            print(f"Unsupported order type: {order_type}")

    except Exception as e:
        logger.error(f"Error in main execution: {str(e)}")
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    import sys  # Ye line add ki hai taaki sys.argv use kar sakein logging mein
    main()