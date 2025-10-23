import sys
import argparse
from src.market_orders import place_market_order
from src.limit_orders import place_limit_order
from src.advanced.stop_limit import place_stop_limit_order
from src.advanced.oco import place_oco_order
from src.advanced.twap import place_twap_order
from src.advanced.grid import place_grid_orders

def main():
    # If no arguments provided, run the UI
    if len(sys.argv) == 1:
        # Import and run UI
        try:
            from src.ui import main as ui_main
            ui_main()
            return
        except ImportError as e:
            print(f"UI module not found: {e}")
            print("Running in command line mode. Use --help for usage.")
            sys.exit(1)
    
    parser = argparse.ArgumentParser(description='Binance Futures Order Bot')
    subparsers = parser.add_subparsers(dest='order_type', help='Type of order to place')
    
    # Market order parser
    market_parser = subparsers.add_parser('market', help='Place a market order')
    market_parser.add_argument('symbol', help='Trading pair (e.g., BTCUSDT)')
    market_parser.add_argument('side', choices=['BUY', 'SELL'], help='Order side')
    market_parser.add_argument('quantity', type=float, help='Quantity to trade')
    
    # Limit order parser
    limit_parser = subparsers.add_parser('limit', help='Place a limit order')
    limit_parser.add_argument('symbol', help='Trading pair (e.g., BTCUSDT)')
    limit_parser.add_argument('side', choices=['BUY', 'SELL'], help='Order side')
    limit_parser.add_argument('quantity', type=float, help='Quantity to trade')
    limit_parser.add_argument('price', type=float, help='Limit price')
    
    # Stop-limit order parser
    stop_limit_parser = subparsers.add_parser('stop_limit', help='Place a stop-limit order')
    stop_limit_parser.add_argument('symbol', help='Trading pair (e.g., BTCUSDT)')
    stop_limit_parser.add_argument('side', choices=['BUY', 'SELL'], help='Order side')
    stop_limit_parser.add_argument('quantity', type=float, help='Quantity to trade')
    stop_limit_parser.add_argument('stop_price', type=float, help='Stop price')
    stop_limit_parser.add_argument('limit_price', type=float, help='Limit price')
    
    # OCO order parser
    oco_parser = subparsers.add_parser('oco', help='Place an OCO order')
    oco_parser.add_argument('symbol', help='Trading pair (e.g., BTCUSDT)')
    oco_parser.add_argument('side', choices=['BUY', 'SELL'], help='Order side')
    oco_parser.add_argument('quantity', type=float, help='Quantity to trade')
    oco_parser.add_argument('stop_price', type=float, help='Stop price')
    oco_parser.add_argument('stop_limit_price', type=float, help='Stop limit price')
    oco_parser.add_argument('take_profit_price', type=float, help='Take profit price')
    
    # TWAP order parser
    twap_parser = subparsers.add_parser('twap', help='Place a TWAP order')
    twap_parser.add_argument('symbol', help='Trading pair (e.g., BTCUSDT)')
    twap_parser.add_argument('side', choices=['BUY', 'SELL'], help='Order side')
    twap_parser.add_argument('total_quantity', type=float, help='Total quantity to trade')
    twap_parser.add_argument('duration_minutes', type=int, help='Duration in minutes')
    twap_parser.add_argument('interval_seconds', type=int, nargs='?', default=30, help='Interval between orders in seconds (default: 30)')
    
    # Grid order parser
    grid_parser = subparsers.add_parser('grid', help='Place grid orders')
    grid_parser.add_argument('symbol', help='Trading pair (e.g., BTCUSDT)')
    grid_parser.add_argument('upper_price', type=float, help='Upper price boundary')
    grid_parser.add_argument('lower_price', type=float, help='Lower price boundary')
    grid_parser.add_argument('num_grids', type=int, help='Number of grid levels')
    grid_parser.add_argument('quantity_per_grid', type=float, help='Quantity per grid level')
    
    # UI parser
    subparsers.add_parser('ui', help='Launch interactive UI')
    
    args = parser.parse_args()
    
    if args.order_type == 'ui':
        # Run UI
        try:
            from src.ui import main as ui_main
            ui_main()
        except ImportError as e:
            print(f"UI module not found: {e}")
        except Exception as e:
            print(f"Error launching UI: {e}")
        return
    
    if args.order_type == 'market':
        result = place_market_order(args.symbol, args.side, args.quantity)
        if result:
            print("Market order placed successfully!")
            print(result)
        else:
            print("Failed to place market order")
            sys.exit(1)
    
    elif args.order_type == 'limit':
        result = place_limit_order(args.symbol, args.side, args.quantity, args.price)
        if result:
            print("Limit order placed successfully!")
            print(result)
        else:
            print("Failed to place limit order")
            sys.exit(1)
    
    elif args.order_type == 'stop_limit':
        result = place_stop_limit_order(args.symbol, args.side, args.quantity, args.stop_price, args.limit_price)
        if result:
            print("Stop-limit order placed successfully!")
            print(result)
        else:
            print("Failed to place stop-limit order")
            sys.exit(1)
    
    elif args.order_type == 'oco':
        result = place_oco_order(args.symbol, args.side, args.quantity, args.stop_price, args.stop_limit_price, args.take_profit_price)
        if result:
            print("OCO order placed successfully!")
            print(result)
        else:
            print("Failed to place OCO order")
            sys.exit(1)
    
    elif args.order_type == 'twap':
        results = place_twap_order(args.symbol, args.side, args.total_quantity, args.duration_minutes, args.interval_seconds)
        if results:
            print(f"TWAP order completed! {len(results)} orders executed successfully.")
            for i, result in enumerate(results):
                print(f"Order {i+1}: {result}")
        else:
            print("TWAP order failed to execute any orders")
            sys.exit(1)
    
    elif args.order_type == 'grid':
        result = place_grid_orders(args.symbol, args.upper_price, args.lower_price, args.num_grids, args.quantity_per_grid)
        if result['buy_orders'] or result['sell_orders']:
            print(f"Grid orders placed successfully!")
            print(f"Buy orders: {len(result['buy_orders'])}")
            print(f"Sell orders: {len(result['sell_orders'])}")
        else:
            print("Failed to place grid orders")
            sys.exit(1)
    
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main()