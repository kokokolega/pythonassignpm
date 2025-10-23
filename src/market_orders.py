import sys
from src.binance_client import BinanceClient

def place_market_order(symbol, side, quantity):
    """
    Place a market order on Binance Futures
    
    Args:
        symbol (str): Trading pair (e.g., 'BTCUSDT')
        side (str): 'BUY' or 'SELL'
        quantity (float): Quantity to trade
    
    Returns:
        dict: Order response or None if failed
    """
    client = None
    try:
        client = BinanceClient()
        client.log_action("MARKET_ORDER", f"Placing market order: {side} {quantity} {symbol}")
        
        # Validate inputs
        if not symbol or not isinstance(symbol, str):
            raise ValueError("Invalid symbol")
        
        if side.upper() not in ['BUY', 'SELL']:
            raise ValueError("Side must be either 'BUY' or 'SELL'")
        
        if not isinstance(quantity, (int, float)) or quantity <= 0:
            raise ValueError("Quantity must be a positive number")
        
        # Place market order
        response = client.client.new_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='MARKET',
            quantity=quantity
        )
        
        client.log_action("MARKET_ORDER_SUCCESS", f"Order placed successfully: {response}")
        return response
        
    except Exception as e:
        if client:
            client.log_error("MARKET_ORDER_FAILED", str(e))
        print(f"Error placing market order: {e}")
        return None

def main():
    if len(sys.argv) != 4:
        print("Usage: python market_orders.py <symbol> <side> <quantity>")
        print("Example: python market_orders.py BTCUSDT BUY 0.01")
        sys.exit(1)
    
    symbol = sys.argv[1]
    side = sys.argv[2]
    quantity = float(sys.argv[3])
    
    result = place_market_order(symbol, side, quantity)
    if result:
        print("Market order placed successfully!")
        print(result)
    else:
        print("Failed to place market order")
        sys.exit(1)

if __name__ == "__main__":
    main()