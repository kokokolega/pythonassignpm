import sys
from src.binance_client import BinanceClient

def place_limit_order(symbol, side, quantity, price):
    """
    Place a limit order on Binance Futures
    
    Args:
        symbol (str): Trading pair (e.g., 'BTCUSDT')
        side (str): 'BUY' or 'SELL'
        quantity (float): Quantity to trade
        price (float): Limit price
    
    Returns:
        dict: Order response or None if failed
    """
    client = None
    try:
        client = BinanceClient()
        client.log_action("LIMIT_ORDER", f"Placing limit order: {side} {quantity} {symbol} @ {price}")
        
        # Validate inputs
        if not symbol or not isinstance(symbol, str):
            raise ValueError("Invalid symbol")
        
        if side.upper() not in ['BUY', 'SELL']:
            raise ValueError("Side must be either 'BUY' or 'SELL'")
        
        if not isinstance(quantity, (int, float)) or quantity <= 0:
            raise ValueError("Quantity must be a positive number")
        
        if not isinstance(price, (int, float)) or price <= 0:
            raise ValueError("Price must be a positive number")
        
        # Place limit order
        response = client.client.new_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='LIMIT',
            quantity=quantity,
            price=price,
            timeInForce='GTC'  # Good Til Cancelled
        )
        
        client.log_action("LIMIT_ORDER_SUCCESS", f"Order placed successfully: {response}")
        return response
        
    except Exception as e:
        if client:
            client.log_error("LIMIT_ORDER_FAILED", str(e))
        print(f"Error placing limit order: {e}")
        return None

def main():
    if len(sys.argv) != 5:
        print("Usage: python limit_orders.py <symbol> <side> <quantity> <price>")
        print("Example: python limit_orders.py BTCUSDT BUY 0.01 50000")
        sys.exit(1)
    
    symbol = sys.argv[1]
    side = sys.argv[2]
    quantity = float(sys.argv[3])
    price = float(sys.argv[4])
    
    result = place_limit_order(symbol, side, quantity, price)
    if result:
        print("Limit order placed successfully!")
        print(result)
    else:
        print("Failed to place limit order")
        sys.exit(1)

if __name__ == "__main__":
    main()