import sys
from src.binance_client import BinanceClient

def place_stop_limit_order(symbol, side, quantity, stop_price, limit_price):
    """
    Place a stop-limit order on Binance Futures
    
    Args:
        symbol (str): Trading pair (e.g., 'BTCUSDT')
        side (str): 'BUY' or 'SELL'
        quantity (float): Quantity to trade
        stop_price (float): Price at which the order is triggered
        limit_price (float): Limit price for the order
    
    Returns:
        dict: Order response or None if failed
    """
    client = None
    try:
        client = BinanceClient()
        client.log_action("STOP_LIMIT_ORDER", 
                         f"Placing stop-limit order: {side} {quantity} {symbol} Stop: {stop_price} Limit: {limit_price}")
        
        # Validate inputs
        if not symbol or not isinstance(symbol, str):
            raise ValueError("Invalid symbol")
        
        if side.upper() not in ['BUY', 'SELL']:
            raise ValueError("Side must be either 'BUY' or 'SELL'")
        
        if not isinstance(quantity, (int, float)) or quantity <= 0:
            raise ValueError("Quantity must be a positive number")
        
        if not isinstance(stop_price, (int, float)) or stop_price <= 0:
            raise ValueError("Stop price must be a positive number")
        
        if not isinstance(limit_price, (int, float)) or limit_price <= 0:
            raise ValueError("Limit price must be a positive number")
        
        # Place stop-limit order
        response = client.client.new_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='STOP',
            quantity=quantity,
            price=limit_price,
            stopPrice=stop_price,
            timeInForce='GTC'  # Good Til Cancelled
        )
        
        client.log_action("STOP_LIMIT_ORDER_SUCCESS", f"Order placed successfully: {response}")
        return response
        
    except Exception as e:
        if client:
            client.log_error("STOP_LIMIT_ORDER_FAILED", str(e))
        print(f"Error placing stop-limit order: {e}")
        return None

def main():
    if len(sys.argv) != 6:
        print("Usage: python stop_limit.py <symbol> <side> <quantity> <stop_price> <limit_price>")
        print("Example: python stop_limit.py BTCUSDT BUY 0.01 49000 50000")
        sys.exit(1)
    
    symbol = sys.argv[1]
    side = sys.argv[2]
    quantity = float(sys.argv[3])
    stop_price = float(sys.argv[4])
    limit_price = float(sys.argv[5])
    
    result = place_stop_limit_order(symbol, side, quantity, stop_price, limit_price)
    if result:
        print("Stop-limit order placed successfully!")
        print(result)
    else:
        print("Failed to place stop-limit order")
        sys.exit(1)

if __name__ == "__main__":
    main()