import os
from binance.cm_futures import CMFutures
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

class BinanceClient:
    def __init__(self):
        # Configure logging
        logging.basicConfig(
            filename='bot.log',
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
        
        # Initialize Binance Futures client
        api_key = os.getenv('BINANCE_API_KEY')
        api_secret = os.getenv('BINANCE_API_SECRET')
        
        if not api_key or not api_secret:
            self.logger.error("BINANCE_API_KEY or BINANCE_API_SECRET not found in environment variables")
            raise ValueError("API credentials not found. Please set BINANCE_API_KEY and BINANCE_API_SECRET in .env file")
        
        self.client = CMFutures(key=api_key, secret=api_secret)
    
    def log_action(self, action, details):
        """Log bot actions"""
        self.logger.info(f"{action}: {details}")
    
    def log_error(self, error, details):
        """Log errors"""
        self.logger.error(f"ERROR - {error}: {details}")