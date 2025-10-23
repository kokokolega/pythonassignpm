"""
UI module for the Binance Futures Order Bot
Provides a text-based menu interface for easier interaction
"""

import os
import sys
from typing import Dict, Any

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Print the application header"""
    clear_screen()
    print("=" * 60)
    print("           BINANCE FUTURES ORDER BOT")
    print("           =========================")
    print("=" * 60)
    print()

def print_menu():
    """Print the main menu options"""
    print("MAIN MENU")
    print("---------")
    print("1. Market Order")
    print("2. Limit Order")
    print("3. Stop-Limit Order")
    print("4. OCO (One-Cancels-the-Other) Order")
    print("5. TWAP Order")
    print("6. Grid Order")
    print("7. View Log File")
    print("8. Help")
    print("0. Exit")
    print()

def get_user_choice() -> str:
    """Get user choice from menu"""
    while True:
        try:
            choice = input("Enter your choice (0-8): ").strip()
            if choice in ['0', '1', '2', '3', '4', '5', '6', '7', '8']:
                return choice
            else:
                print("Invalid choice. Please enter a number between 0-8.")
        except KeyboardInterrupt:
            print("\nExiting...")
            sys.exit(0)
        except Exception as e:
            print(f"Error: {e}")

def get_input(prompt: str, input_type: type = str, required: bool = True) -> Any:
    """Get user input with validation"""
    while True:
        try:
            value = input(prompt).strip()
            if not value and required:
                print("This field is required.")
                continue
            
            if not value and not required:
                return None
            
            if input_type == float:
                return float(value)
            elif input_type == int:
                return int(value)
            else:
                return value
        except ValueError:
            print(f"Invalid input. Please enter a valid {input_type.__name__}.")
        except KeyboardInterrupt:
            print("\nOperation cancelled.")
            return None

def confirm_action(message: str = "Do you want to proceed?") -> bool:
    """Ask user for confirmation"""
    while True:
        choice = input(f"{message} (y/n): ").strip().lower()
        if choice in ['y', 'yes']:
            return True
        elif choice in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' for yes or 'n' for no.")

def display_order_details(order_type: str, params: Dict[str, Any]):
    """Display order details before execution"""
    print(f"\n{order_type.upper()} ORDER DETAILS")
    print("-" * 30)
    for key, value in params.items():
        print(f"{key.replace('_', ' ').title()}: {value}")
    print()

def view_log_file():
    """Display the contents of the log file"""
    log_file = "bot.log"
    try:
        if os.path.exists(log_file):
            with open(log_file, "r") as f:
                lines = f.readlines()
                if lines:
                    print("\nLOG FILE CONTENTS")
                    print("-" * 30)
                    # Show last 20 lines
                    for line in lines[-20:]:
                        print(line.strip())
                else:
                    print("\nLog file is empty.")
        else:
            print(f"\nLog file '{log_file}' not found.")
    except Exception as e:
        print(f"\nError reading log file: {e}")
    
    input("\nPress Enter to continue...")

def show_help():
    """Display help information"""
    print("\nHELP INFORMATION")
    print("-" * 30)
    print("This is a Binance Futures Order Bot that supports multiple order types:")
    print("1. Market Order: Immediate execution at best available price")
    print("2. Limit Order: Order at a specific price")
    print("3. Stop-Limit Order: Conditional order with stop and limit prices")
    print("4. OCO Order: One-Cancels-the-Other with stop-loss and take-profit")
    print("5. TWAP Order: Time-Weighted Average Price for large orders")
    print("6. Grid Order: Automated buy-low/sell-high strategy")
    print("\nFor detailed usage instructions, please refer to the README.md file.")
    input("\nPress Enter to continue...")

def run_market_order():
    """Run market order interface"""
    print("\nMARKET ORDER")
    print("-" * 20)
    
    symbol = get_input("Symbol (e.g., BTCUSDT): ")
    if symbol is None:
        return
    
    side = get_input("Side (BUY/SELL): ")
    if side is None:
        return
    side = side.upper()
    
    try:
        quantity = get_input("Quantity: ", float)
        if quantity is None:
            return
    except:
        return
    
    params = {
        "symbol": symbol,
        "side": side,
        "quantity": quantity
    }
    
    display_order_details("Market", params)
    
    if confirm_action():
        try:
            # Import and execute market order
            from src.market_orders import place_market_order
            result = place_market_order(symbol, side, quantity)
            if result:
                print("\n✅ Market order placed successfully!")
                print(f"Order ID: {result.get('orderId', 'N/A')}")
            else:
                print("\n❌ Failed to place market order.")
        except Exception as e:
            print(f"\n❌ Error placing market order: {e}")
    else:
        print("\nOperation cancelled.")
    
    input("\nPress Enter to continue...")

def run_limit_order():
    """Run limit order interface"""
    print("\nLIMIT ORDER")
    print("-" * 20)
    
    symbol = get_input("Symbol (e.g., BTCUSDT): ")
    if symbol is None:
        return
    
    side = get_input("Side (BUY/SELL): ")
    if side is None:
        return
    side = side.upper()
    
    try:
        quantity = get_input("Quantity: ", float)
        if quantity is None:
            return
    except:
        return
    
    try:
        price = get_input("Limit Price: ", float)
        if price is None:
            return
    except:
        return
    
    params = {
        "symbol": symbol,
        "side": side,
        "quantity": quantity,
        "price": price
    }
    
    display_order_details("Limit", params)
    
    if confirm_action():
        try:
            # Import and execute limit order
            from src.limit_orders import place_limit_order
            result = place_limit_order(symbol, side, quantity, price)
            if result:
                print("\n✅ Limit order placed successfully!")
                print(f"Order ID: {result.get('orderId', 'N/A')}")
            else:
                print("\n❌ Failed to place limit order.")
        except Exception as e:
            print(f"\n❌ Error placing limit order: {e}")
    else:
        print("\nOperation cancelled.")
    
    input("\nPress Enter to continue...")

def run_stop_limit_order():
    """Run stop-limit order interface"""
    print("\nSTOP-LIMIT ORDER")
    print("-" * 20)
    
    symbol = get_input("Symbol (e.g., BTCUSDT): ")
    if symbol is None:
        return
    
    side = get_input("Side (BUY/SELL): ")
    if side is None:
        return
    side = side.upper()
    
    try:
        quantity = get_input("Quantity: ", float)
        if quantity is None:
            return
    except:
        return
    
    try:
        stop_price = get_input("Stop Price: ", float)
        if stop_price is None:
            return
    except:
        return
    
    try:
        limit_price = get_input("Limit Price: ", float)
        if limit_price is None:
            return
    except:
        return
    
    params = {
        "symbol": symbol,
        "side": side,
        "quantity": quantity,
        "stop_price": stop_price,
        "limit_price": limit_price
    }
    
    display_order_details("Stop-Limit", params)
    
    if confirm_action():
        try:
            # Import and execute stop-limit order
            from src.advanced.stop_limit import place_stop_limit_order
            result = place_stop_limit_order(symbol, side, quantity, stop_price, limit_price)
            if result:
                print("\n✅ Stop-limit order placed successfully!")
                print(f"Order ID: {result.get('orderId', 'N/A')}")
            else:
                print("\n❌ Failed to place stop-limit order.")
        except Exception as e:
            print(f"\n❌ Error placing stop-limit order: {e}")
    else:
        print("\nOperation cancelled.")
    
    input("\nPress Enter to continue...")

def run_oco_order():
    """Run OCO order interface"""
    print("\nOCO (ONE-CANCELS-THE-OTHER) ORDER")
    print("-" * 35)
    
    symbol = get_input("Symbol (e.g., BTCUSDT): ")
    if symbol is None:
        return
    
    side = get_input("Side (BUY/SELL): ")
    if side is None:
        return
    side = side.upper()
    
    try:
        quantity = get_input("Quantity: ", float)
        if quantity is None:
            return
    except:
        return
    
    try:
        stop_price = get_input("Stop Price: ", float)
        if stop_price is None:
            return
    except:
        return
    
    try:
        stop_limit_price = get_input("Stop Limit Price: ", float)
        if stop_limit_price is None:
            return
    except:
        return
    
    try:
        take_profit_price = get_input("Take Profit Price: ", float)
        if take_profit_price is None:
            return
    except:
        return
    
    params = {
        "symbol": symbol,
        "side": side,
        "quantity": quantity,
        "stop_price": stop_price,
        "stop_limit_price": stop_limit_price,
        "take_profit_price": take_profit_price
    }
    
    display_order_details("OCO", params)
    
    if confirm_action():
        try:
            # Import and execute OCO order
            from src.advanced.oco import place_oco_order
            result = place_oco_order(symbol, side, quantity, stop_price, stop_limit_price, take_profit_price)
            if result:
                print("\n✅ OCO order placed successfully!")
                if isinstance(result, dict) and 'stop_order' in result:
                    print(f"Stop Order ID: {result['stop_order'].get('orderId', 'N/A')}")
                    print(f"Take Profit Order ID: {result['take_profit_order'].get('orderId', 'N/A')}")
            else:
                print("\n❌ Failed to place OCO order.")
        except Exception as e:
            print(f"\n❌ Error placing OCO order: {e}")
    else:
        print("\nOperation cancelled.")
    
    input("\nPress Enter to continue...")

def run_twap_order():
    """Run TWAP order interface"""
    print("\nTWAP (TIME-WEIGHTED AVERAGE PRICE) ORDER")
    print("-" * 40)
    
    symbol = get_input("Symbol (e.g., BTCUSDT): ")
    if symbol is None:
        return
    
    side = get_input("Side (BUY/SELL): ")
    if side is None:
        return
    side = side.upper()
    
    try:
        total_quantity = get_input("Total Quantity: ", float)
        if total_quantity is None:
            return
    except:
        return
    
    try:
        duration_minutes = get_input("Duration (minutes): ", int)
        if duration_minutes is None:
            return
    except:
        return
    
    try:
        interval_seconds = get_input("Interval (seconds, default 30): ", int, required=False)
        if interval_seconds is None:
            interval_seconds = 30
    except:
        interval_seconds = 30
    
    params = {
        "symbol": symbol,
        "side": side,
        "total_quantity": total_quantity,
        "duration_minutes": duration_minutes,
        "interval_seconds": interval_seconds
    }
    
    display_order_details("TWAP", params)
    
    if confirm_action("Do you want to proceed with the TWAP order? This will place multiple orders over time."):
        try:
            # Import and execute TWAP order
            from src.advanced.twap import place_twap_order
            print("\nExecuting TWAP order... This may take a few minutes.")
            results = place_twap_order(symbol, side, total_quantity, duration_minutes, interval_seconds)
            if results:
                print(f"\n✅ TWAP order completed! {len(results)} orders executed successfully.")
            else:
                print("\n❌ Failed to execute TWAP order.")
        except Exception as e:
            print(f"\n❌ Error executing TWAP order: {e}")
    else:
        print("\nOperation cancelled.")
    
    input("\nPress Enter to continue...")

def run_grid_order():
    """Run grid order interface"""
    print("\nGRID ORDER")
    print("-" * 20)
    
    symbol = get_input("Symbol (e.g., BTCUSDT): ")
    if symbol is None:
        return
    
    try:
        upper_price = get_input("Upper Price: ", float)
        if upper_price is None:
            return
    except:
        return
    
    try:
        lower_price = get_input("Lower Price: ", float)
        if lower_price is None:
            return
    except:
        return
    
    try:
        num_grids = get_input("Number of Grids: ", int)
        if num_grids is None:
            return
    except:
        return
    
    try:
        quantity_per_grid = get_input("Quantity per Grid: ", float)
        if quantity_per_grid is None:
            return
    except:
        return
    
    params = {
        "symbol": symbol,
        "upper_price": upper_price,
        "lower_price": lower_price,
        "num_grids": num_grids,
        "quantity_per_grid": quantity_per_grid
    }
    
    display_order_details("Grid", params)
    
    if confirm_action():
        try:
            # Import and execute grid order
            from src.advanced.grid import place_grid_orders
            result = place_grid_orders(symbol, upper_price, lower_price, num_grids, quantity_per_grid)
            if result and (result['buy_orders'] or result['sell_orders']):
                print(f"\n✅ Grid orders placed successfully!")
                print(f"Buy orders: {len(result['buy_orders'])}")
                print(f"Sell orders: {len(result['sell_orders'])}")
            else:
                print("\n❌ Failed to place grid orders.")
        except Exception as e:
            print(f"\n❌ Error placing grid orders: {e}")
    else:
        print("\nOperation cancelled.")
    
    input("\nPress Enter to continue...")

def main():
    """Main UI loop"""
    while True:
        print_header()
        print_menu()
        choice = get_user_choice()
        
        if choice == '0':
            print("\nThank you for using Binance Futures Order Bot!")
            sys.exit(0)
        elif choice == '1':
            run_market_order()
        elif choice == '2':
            run_limit_order()
        elif choice == '3':
            run_stop_limit_order()
        elif choice == '4':
            run_oco_order()
        elif choice == '5':
            run_twap_order()
        elif choice == '6':
            run_grid_order()
        elif choice == '7':
            view_log_file()
        elif choice == '8':
            show_help()

if __name__ == "__main__":
    main()