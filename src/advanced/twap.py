import sys
import time
from src.binance_client import BinanceClient

def place_twap_order(symbol, side, total_quantity, duration_minutes, interval_seconds=30):
    """
    Place a TWAP (Time-Weighted Average Price) order on Binance Futures
    
    Args:
        symbol (str): Trading pair (e.g., 'BTCUSDT')
        side (str): 'BUY' or 'SELL'
        total_quantity (float): Total quantity to trade
        duration_minutes (int): Total duration for the TWAP execution in minutes
        interval_seconds (int): Interval between orders in seconds (default: 30)
    
    Returns:
        list: List of order responses
    """
    client = None
    try:
        client = BinanceClient()
        client.log_action("TWAP_ORDER_START", 
                         f"Starting TWAP order: {side} {total_quantity} {symbol} over {duration_minutes} minutes")
        
        # Validate inputs
        if not symbol or not isinstance(symbol, str):
            raise ValueError("Invalid symbol")
        
        if side.upper() not in ['BUY', 'SELL']:
            raise ValueError("Side must be either 'BUY' or 'SELL'")
        
        if not isinstance(total_quantity, (int, float)) or total_quantity <= 0:
            raise ValueError("Total quantity must be a positive number")
        
        if not isinstance(duration_minutes, int) or duration_minutes <= 0:
            raise ValueError("Duration must be a positive integer")
        
        if not isinstance(interval_seconds, int) or interval_seconds <= 0:
            raise ValueError("Interval must be a positive integer")
        
        # Calculate number of orders
        duration_seconds = duration_minutes * 60
        num_orders = max(1, duration_seconds // interval_seconds)
        quantity_per_order = total_quantity / num_orders
        
        client.log_action("TWAP_ORDER_DETAILS", 
                         f"TWAP parameters: {num_orders} orders of {quantity_per_order} each, every {interval_seconds} seconds")
        
        results = []
        successful_orders = 0
        
        # Place orders at intervals
        for i in range(num_orders):
            try:
                # Place market order for simplicity (can be modified to use limit orders)
                order_response = client.client.new_order(
                    symbol=symbol.upper(),
                    side=side.upper(),
                    type='MARKET',
                    quantity=round(quantity_per_order, 6)  # Round to 6 decimal places
                )
                
                results.append(order_response)
                successful_orders += 1
                
                client.log_action("TWAP_ORDER_EXECUTED", 
                                 f"TWAP order {i+1}/{num_orders} executed: {order_response}")
                
                # Wait for next interval except for the last order
                if i < num_orders - 1:
                    time.sleep(interval_seconds)
                    
            except Exception as e:
                client.log_error("TWAP_ORDER_FAILED", f"Failed to place TWAP order {i+1}: {str(e)}")
                print(f"Warning: Failed to place TWAP order {i+1}: {e}")
                # Continue with next order
        
        client.log_action("TWAP_ORDER_COMPLETE", 
                         f"TWAP execution completed: {successful_orders}/{num_orders} orders successful")
        
        return results
        
    except Exception as e:
        if client:
            client.log_error("TWAP_ORDER_ERROR", str(e))
        print(f"Error in TWAP order execution: {e}")
        return []

def main():
    if len(sys.argv) < 5 or len(sys.argv) > 6:
        print("Usage: python twap.py <symbol> <side> <total_quantity> <duration_minutes> [interval_seconds]")
        print("Example: python twap.py BTCUSDT BUY 0.1 10 30")
        sys.exit(1)
    
    symbol = sys.argv[1]
    side = sys.argv[2]
    total_quantity = float(sys.argv[3])
    duration_minutes = int(sys.argv[4])
    interval_seconds = int(sys.argv[5]) if len(sys.argv) > 5 else 30
    
    results = place_twap_order(symbol, side, total_quantity, duration_minutes, interval_seconds)
    
    if results:
        print(f"TWAP order completed! {len(results)} orders executed successfully.")
        for i, result in enumerate(results):
            print(f"Order {i+1}: {result}")
    else:
        print("TWAP order failed to execute any orders")
        sys.exit(1)

if __name__ == "__main__":
    main()