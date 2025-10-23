"""
Script to verify the project structure and file integrity
"""

import os
import sys

def verify_structure():
    """Verify that all required files are present"""
    required_files = [
        "README.md",
        "requirements.txt",
        "report.pdf",
        "report.md",
        "USAGE.md",
        "SUMMARY.md",
        "GITHUB_SETUP.md",
        ".gitignore",
        ".env.example",
        "src/binance_client.py",
        "src/market_orders.py",
        "src/limit_orders.py",
        "src/bot_controller.py",
        "src/ui.py",
        "src/advanced/stop_limit.py",
        "src/advanced/oco.py",
        "src/advanced/twap.py",
        "src/advanced/grid.py",
        "test_bot.py",
        "demo.py",
        "generate_pdf.py",
        "run_bot.bat",
        "verify_structure.py"
    ]
    
    missing_files = []
    present_files = []
    
    print("Verifying project structure...")
    print("=" * 40)
    
    for file_path in required_files:
        if os.path.exists(file_path):
            present_files.append(file_path)
            print(f"✓ {file_path}")
        else:
            missing_files.append(file_path)
            print(f"✗ {file_path}")
    
    print("=" * 40)
    print(f"Files present: {len(present_files)}")
    print(f"Files missing: {len(missing_files)}")
    
    if missing_files:
        print("\nMissing files:")
        for file_path in missing_files:
            print(f"  - {file_path}")
        return False
    else:
        print("\nAll required files are present!")
        return True

def verify_imports():
    """Verify that all modules can be imported"""
    modules = [
        "src.binance_client",
        "src.market_orders",
        "src.limit_orders",
        "src.bot_controller",
        "src.ui",
        "src.advanced.stop_limit",
        "src.advanced.oco",
        "src.advanced.twap",
        "src.advanced.grid"
    ]
    
    print("\nVerifying module imports...")
    print("=" * 40)
    
    failed_imports = []
    successful_imports = []
    
    for module in modules:
        try:
            __import__(module)
            successful_imports.append(module)
            print(f"✓ {module}")
        except Exception as e:
            failed_imports.append((module, str(e)))
            print(f"✗ {module} - {e}")
    
    print("=" * 40)
    print(f"Successful imports: {len(successful_imports)}")
    print(f"Failed imports: {len(failed_imports)}")
    
    if failed_imports:
        print("\nFailed imports:")
        for module, error in failed_imports:
            print(f"  - {module}: {error}")
        return False
    else:
        print("\nAll modules imported successfully!")
        return True

def main():
    """Main verification function"""
    print("Binance Futures Order Bot - Project Verification")
    print("=" * 50)
    
    structure_ok = verify_structure()
    imports_ok = verify_imports()
    
    print("\n" + "=" * 50)
    if structure_ok and imports_ok:
        print("✓ All verifications passed! The project is ready for submission.")
        return 0
    else:
        print("✗ Some verifications failed. Please check the issues above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())