"""
Script to generate PDF report from markdown content
"""

from fpdf import FPDF
import os

def create_pdf_report():
    """Create a PDF report from the markdown content"""
    
    # Create instance of FPDF class
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Set font for the title
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, "Binance Futures Order Bot - Technical Report", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(10)
    
    # Add content sections
    sections = [
        {
            "title": "Project Overview",
            "content": "This project implements a comprehensive CLI-based trading bot for Binance USDT-M Futures with support for multiple order types, robust logging, validation, and documentation. The bot provides both basic and advanced trading functionalities with a focus on risk management and execution strategies."
        },
        {
            "title": "Features Implemented",
            "content": "Core Orders (Mandatory):\n1. Market Orders - Immediate execution at the best available price\n2. Limit Orders - Price-specific order placement\n\nAdvanced Orders (Bonus):\n1. Stop-Limit Orders - Conditional order execution\n2. OCO (One-Cancels-the-Other) Orders - Dual order placement\n3. TWAP Strategy - Algorithmic order slicing\n4. Grid Trading Strategy - Automated buy-low/sell-high"
        },
        {
            "title": "Technical Architecture",
            "content": "The bot follows a modular architecture with separate modules for each order type. All modules share a common Binance client for API communication and logging. The bot controller provides a unified interface for all order types."
        },
        {
            "title": "Validation & Logging",
            "content": "Input Validation:\n- Symbol format validation\n- Side parameter validation\n- Quantity and price threshold checks\n- Parameter type and range validation\n\nLogging System:\n- Structured logging with timestamps\n- Action-based log categorization\n- Error trace recording\n- File-based persistence (bot.log)"
        },
        {
            "title": "Usage Examples",
            "content": "Market Order: python src/bot_controller.py market BTCUSDT BUY 0.01\nLimit Order: python src/bot_controller.py limit BTCUSDT BUY 0.01 50000\nStop-Limit Order: python src/bot_controller.py stop_limit BTCUSDT BUY 0.01 49000 50000\nOCO Order: python src/bot_controller.py oco BTCUSDT BUY 0.01 49000 48900 51000\nTWAP Order: python src/bot_controller.py twap BTCUSDT BUY 0.1 10 30\nGrid Orders: python src/bot_controller.py grid BTCUSDT 52000 48000 5 0.01"
        },
        {
            "title": "Security Considerations",
            "content": "1. API Key Management - Environment variable storage\n2. Input Sanitization - Type checking for all parameters\n3. Error Handling - Graceful failure mechanisms"
        },
        {
            "title": "Conclusion",
            "content": "This Binance Futures Order Bot provides a robust foundation for algorithmic trading with comprehensive order type support, proper validation, and extensive logging. The modular architecture allows for easy extension and maintenance while ensuring security and reliability in live trading environments."
        }
    ]
    
    # Add sections to PDF
    for section in sections:
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 14)
        pdf.cell(0, 10, section["title"], new_x="LMARGIN", new_y="NEXT")
        pdf.ln(5)
        pdf.set_font("Helvetica", size=12)
        
        # Split content into lines and add to PDF
        content_lines = section["content"].split('\n')
        for line in content_lines:
            # Handle empty lines
            if line.strip() == "":
                pdf.ln(5)
            else:
                pdf.cell(0, 10, line, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(5)
    
    # Save the PDF
    pdf.output("report.pdf")
    print("PDF report generated successfully!")

if __name__ == "__main__":
    create_pdf_report()