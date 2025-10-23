"""
Demo script to show how to use the Binance Futures Order Bot
"""

import subprocess
import sys

def run_command(command):
    """Run a command and print its output"""
    print(f"Running: {command}")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print("Success!")
            if result.stdout:
                print(f"Output: {result.stdout}")
        else:
            print(f"Error: {result.stderr}")
    except Exception as e:
        print(f"Exception: {e}")
    print("-" * 50)

def demo_bot():
    """Demo the bot functionality"""
    print("Binance Futures Order Bot Demo")
    print("=" * 40)
    
    # Show help
    print("1. Showing help for the bot controller:")
    run_command("py src/bot_controller.py --help")
    
    # Show help for specific order types
    print("2. Showing help for market orders:")
    run_command("py src/bot_controller.py market --help")
    
    print("3. Showing help for limit orders:")
    run_command("py src/bot_controller.py limit --help")
    
    print("4. Showing help for stop-limit orders:")
    run_command("py src/bot_controller.py stop_limit --help")
    
    print("5. Showing help for OCO orders:")
    run_command("py src/bot_controller.py oco --help")
    
    print("6. Showing help for TWAP orders:")
    run_command("py src/bot_controller.py twap --help")
    
    print("7. Showing help for grid orders:")
    run_command("py src/bot_controller.py grid --help")
    
    print("Demo completed! Note: Actual trading requires valid API keys.")

if __name__ == "__main__":
    demo_bot()