import sys
from src.binance_client import BinanceClient

def place_oco_order(symbol, side, quantity, stop_price, stop_limit_price, take_profit_price):
    """
    Place an OCO (One-Cancels-the-Other) order on Binance Futures
    
    Args:
        symbol (str): Trading pair (e.g., 'BTCUSDT')
        side (str): 'BUY' or 'SELL'
        quantity (float): Quantity to trade
        stop_price (float): Stop price for stop-limit order
        stop_limit_price (float): Limit price for stop order
        take_profit_price (float): Take profit limit price
    
    Returns:
        dict: Order response or None if failed
    """
    client = None
    try:
        client = BinanceClient()
        client.log_action("OCO_ORDER", 
                         f"Placing OCO order: {side} {quantity} {symbol} Stop: {stop_price} TP: {take_profit_price}")
        
        # Validate inputs
        if not symbol or not isinstance(symbol, str):
            raise ValueError("Invalid symbol")
        
        if side.upper() not in ['BUY', 'SELL']:
            raise ValueError("Side must be either 'BUY' or 'SELL'")
        
        if not isinstance(quantity, (int, float)) or quantity <= 0:
            raise ValueError("Quantity must be a positive number")
        
        if not isinstance(stop_price, (int, float)) or stop_price <= 0:
            raise ValueError("Stop price must be a positive number")
        
        if not isinstance(stop_limit_price, (int, float)) or stop_limit_price <= 0:
            raise ValueError("Stop limit price must be a positive number")
        
        if not isinstance(take_profit_price, (int, float)) or take_profit_price <= 0:
            raise ValueError("Take profit price must be a positive number")
        
        # Place OCO order
        # Note: Binance Futures may not support OCO orders directly, so we'll place two conditional orders
        # For simplicity, we'll place a stop-limit and a take-profit limit order separately
        stop_order = client.client.new_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='STOP',
            quantity=quantity,
            price=stop_limit_price,
            stopPrice=stop_price,
            timeInForce='GTC'
        )
        
        # Reverse side for take profit (if buying, take profit is selling, and vice versa)
        take_profit_side = 'SELL' if side.upper() == 'BUY' else 'BUY'
        take_profit_order = client.client.new_order(
            symbol=symbol.upper(),
            side=take_profit_side,
            type='LIMIT',
            quantity=quantity,
            price=take_profit_price,
            timeInForce='GTC'
        )
        
        client.log_action("OCO_ORDER_SUCCESS", 
                         f"OCO orders placed successfully: Stop={stop_order}, TakeProfit={take_profit_order}")
        return {
            'stop_order': stop_order,
            'take_profit_order': take_profit_order
        }
        
    except Exception as e:
        if client:
            client.log_error("OCO_ORDER_FAILED", str(e))
        print(f"Error placing OCO order: {e}")
        return None

def main():
    if len(sys.argv) != 7:
        print("Usage: python oco.py <symbol> <side> <quantity> <stop_price> <stop_limit_price> <take_profit_price>")
        print("Example: python oco.py BTCUSDT BUY 0.01 49000 48900 51000")
        sys.exit(1)
    
    symbol = sys.argv[1]
    side = sys.argv[2]
    quantity = float(sys.argv[3])
    stop_price = float(sys.argv[4])
    stop_limit_price = float(sys.argv[5])
    take_profit_price = float(sys.argv[6])
    
    result = place_oco_order(symbol, side, quantity, stop_price, stop_limit_price, take_profit_price)
    if result:
        print("OCO order placed successfully!")
        print(result)
    else:
        print("Failed to place OCO order")
        sys.exit(1)

if __name__ == "__main__":
    main()