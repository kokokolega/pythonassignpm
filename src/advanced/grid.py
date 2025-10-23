import sys
import time
from src.binance_client import BinanceClient

def place_grid_orders(symbol, upper_price, lower_price, num_grids, quantity_per_grid):
    """
    Place grid orders on Binance Futures
    
    Args:
        symbol (str): Trading pair (e.g., 'BTCUSDT')
        upper_price (float): Upper price boundary for the grid
        lower_price (float): Lower price boundary for the grid
        num_grids (int): Number of grid levels
        quantity_per_grid (float): Quantity to trade at each grid level
    
    Returns:
        dict: Dictionary with buy_orders and sell_orders lists
    """
    client = None
    try:
        client = BinanceClient()
        client.log_action("GRID_ORDER_START", 
                         f"Starting grid orders: {symbol} between {lower_price}-{upper_price} with {num_grids} grids")
        
        # Validate inputs
        if not symbol or not isinstance(symbol, str):
            raise ValueError("Invalid symbol")
        
        if not isinstance(upper_price, (int, float)) or upper_price <= 0:
            raise ValueError("Upper price must be a positive number")
        
        if not isinstance(lower_price, (int, float)) or lower_price <= 0:
            raise ValueError("Lower price must be a positive number")
        
        if upper_price <= lower_price:
            raise ValueError("Upper price must be greater than lower price")
        
        if not isinstance(num_grids, int) or num_grids <= 0:
            raise ValueError("Number of grids must be a positive integer")
        
        if not isinstance(quantity_per_grid, (int, float)) or quantity_per_grid <= 0:
            raise ValueError("Quantity per grid must be a positive number")
        
        # Calculate grid prices
        price_step = (upper_price - lower_price) / (num_grids - 1) if num_grids > 1 else 0
        grid_prices = [round(lower_price + i * price_step, 2) for i in range(num_grids)]
        
        client.log_action("GRID_ORDER_PRICES", f"Grid prices: {grid_prices}")
        
        buy_orders = []
        sell_orders = []
        
        # Place buy orders at lower prices
        for i, price in enumerate(grid_prices[:len(grid_prices)//2]):
            try:
                order_response = client.client.new_order(
                    symbol=symbol.upper(),
                    side='BUY',
                    type='LIMIT',
                    quantity=quantity_per_grid,
                    price=price,
                    timeInForce='GTC'
                )
                
                buy_orders.append(order_response)
                client.log_action("GRID_BUY_ORDER_PLACED", f"Buy order placed at {price}: {order_response}")
                
            except Exception as e:
                client.log_error("GRID_BUY_ORDER_FAILED", f"Failed to place buy order at {price}: {str(e)}")
                print(f"Warning: Failed to place buy order at {price}: {e}")
        
        # Place sell orders at higher prices
        for i, price in enumerate(grid_prices[len(grid_prices)//2:]):
            try:
                order_response = client.client.new_order(
                    symbol=symbol.upper(),
                    side='SELL',
                    type='LIMIT',
                    quantity=quantity_per_grid,
                    price=price,
                    timeInForce='GTC'
                )
                
                sell_orders.append(order_response)
                client.log_action("GRID_SELL_ORDER_PLACED", f"Sell order placed at {price}: {order_response}")
                
            except Exception as e:
                client.log_error("GRID_SELL_ORDER_FAILED", f"Failed to place sell order at {price}: {str(e)}")
                print(f"Warning: Failed to place sell order at {price}: {e}")
        
        result = {
            'buy_orders': buy_orders,
            'sell_orders': sell_orders
        }
        
        client.log_action("GRID_ORDER_COMPLETE", 
                         f"Grid orders completed: {len(buy_orders)} buys, {len(sell_orders)} sells")
        
        return result
        
    except Exception as e:
        if client:
            client.log_error("GRID_ORDER_ERROR", str(e))
        print(f"Error in grid order placement: {e}")
        return {'buy_orders': [], 'sell_orders': []}

def main():
    if len(sys.argv) != 6:
        print("Usage: python grid.py <symbol> <upper_price> <lower_price> <num_grids> <quantity_per_grid>")
        print("Example: python grid.py BTCUSDT 52000 48000 5 0.01")
        sys.exit(1)
    
    symbol = sys.argv[1]
    upper_price = float(sys.argv[2])
    lower_price = float(sys.argv[3])
    num_grids = int(sys.argv[4])
    quantity_per_grid = float(sys.argv[5])
    
    result = place_grid_orders(symbol, upper_price, lower_price, num_grids, quantity_per_grid)
    
    if result['buy_orders'] or result['sell_orders']:
        print(f"Grid orders placed successfully!")
        print(f"Buy orders: {len(result['buy_orders'])}")
        print(f"Sell orders: {len(result['sell_orders'])}")
        for order in result['buy_orders']:
            print(f"Buy: {order}")
        for order in result['sell_orders']:
            print(f"Sell: {order}")
    else:
        print("Failed to place grid orders")
        sys.exit(1)

if __name__ == "__main__":
    main()