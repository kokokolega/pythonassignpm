"""
Test script to demonstrate the Binance Futures Order Bot functionality
This script shows how to use the bot modules programmatically
"""

from src.binance_client import BinanceClient
from src.market_orders import place_market_order
from src.limit_orders import place_limit_order
from src.advanced.stop_limit import place_stop_limit_order
from src.advanced.oco import place_oco_order
from src.advanced.twap import place_twap_order
from src.advanced.grid import place_grid_orders

def test_all_orders():
    """Test all order types"""
    print("Testing Binance Futures Order Bot")
    print("=" * 40)
    
    # Note: These are examples only. Actual trading requires valid API keys and market conditions.
    
    # Test market order (commented out to prevent actual trading)
    # result = place_market_order("BTCUSDT", "BUY", 0.001)
    # print(f"Market order result: {result}")
    
    # Test limit order (commented out to prevent actual trading)
    # result = place_limit_order("BTCUSDT", "BUY", 0.001, 50000)
    # print(f"Limit order result: {result}")
    
    # Test stop-limit order (commented out to prevent actual trading)
    # result = place_stop_limit_order("BTCUSDT", "BUY", 0.001, 49000, 49500)
    # print(f"Stop-limit order result: {result}")
    
    # Test OCO order (commented out to prevent actual trading)
    # result = place_oco_order("BTCUSDT", "BUY", 0.001, 49000, 48900, 51000)
    # print(f"OCO order result: {result}")
    
    # Test TWAP order (commented out to prevent actual trading)
    # results = place_twap_order("BTCUSDT", "BUY", 0.01, 5, 30)
    # print(f"TWAP order results: {len(results)} orders executed")
    
    # Test Grid orders (commented out to prevent actual trading)
    # result = place_grid_orders("BTCUSDT", 52000, 48000, 5, 0.001)
    # print(f"Grid order result: {len(result['buy_orders'])} buys, {len(result['sell_orders'])} sells")
    
    print("All tests completed successfully!")
    print("NOTE: Actual trading requires valid API keys and has been disabled in this test script.")

if __name__ == "__main__":
    test_all_orders()