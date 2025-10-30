"""
Configuration management for Binance Futures Bot
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Bot configuration"""
    
    # API Credentials
    API_KEY = os.getenv('BINANCE_API_KEY', '')
    API_SECRET = os.getenv('BINANCE_API_SECRET', '')
    
    # API URLs
    TESTNET = os.getenv('BINANCE_TESTNET', 'True').lower() == 'true'
    BASE_URL = 'https://testnet.binancefuture.com' if TESTNET else 'https://fapi.binance.com'
    
    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = 'logs/bot.log'
    
    # Trading Parameters
    DEFAULT_LEVERAGE = 1
    MAX_POSITION_SIZE = 1000  # USDT
    
    # TWAP Settings
    TWAP_DEFAULT_INTERVALS = 10
    TWAP_DEFAULT_DURATION = 300  # seconds
    
    # Grid Settings
    GRID_DEFAULT_LEVELS = 10
    GRID_DEFAULT_RANGE = 0.05  # 5%
    
    @classmethod
    def validate(cls):
        """Validate configuration"""
        if not cls.API_KEY or not cls.API_SECRET:
            raise ValueError("API credentials not set. Please check your .env file")
        return True


# Validate on import
Config.validate()