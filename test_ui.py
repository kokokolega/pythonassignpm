"""
Test script for the UI module
"""

def test_ui_import():
    """Test that the UI module can be imported"""
    try:
        from src.ui import main
        print("✓ UI module imported successfully")
        return True
    except Exception as e:
        print(f"✗ Failed to import UI module: {e}")
        return False

def test_ui_functions():
    """Test that UI functions can be imported"""
    try:
        from src.ui import (
            clear_screen, 
            print_header, 
            print_menu, 
            get_user_choice,
            get_input,
            confirm_action,
            display_order_details,
            view_log_file,
            show_help
        )
        print("✓ UI functions imported successfully")
        return True
    except Exception as e:
        print(f"✗ Failed to import UI functions: {e}")
        return False

if __name__ == "__main__":
    print("Testing UI module...")
    print("=" * 30)
    
    success = True
    success &= test_ui_import()
    success &= test_ui_functions()
    
    print("=" * 30)
    if success:
        print("✓ All UI tests passed!")
    else:
        print("✗ Some UI tests failed!")