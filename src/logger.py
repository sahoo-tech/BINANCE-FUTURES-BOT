"""
Logging configuration for the trading bot
"""
import logging
import os
from datetime import datetime
from pathlib import Path


class BotLogger:
    """Custom logger for trading bot"""
    
    def __init__(self, name='BinanceBot', log_file='logs/bot.log', level=logging.INFO):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        
        # Create logs directory if it doesn't exist
        Path(log_file).parent.mkdir(parents=True, exist_ok=True)
        
        # File handler
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(level)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(level)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # Add handlers
        if not self.logger.handlers:
            self.logger.addHandler(file_handler)
            self.logger.addHandler(console_handler)
    
    def info(self, message):
        """Log info message"""
        self.logger.info(message)
    
    def error(self, message):
        """Log error message"""
        self.logger.error(message)
    
    def warning(self, message):
        """Log warning message"""
        self.logger.warning(message)
    
    def debug(self, message):
        """Log debug message"""
        self.logger.debug(message)
    
    def order_placed(self, order_type, symbol, side, quantity, price=None):
        """Log order placement"""
        price_str = f" at {price}" if price else ""
        self.info(f"ORDER_PLACED: {order_type} - {side} {quantity} {symbol}{price_str}")
    
    def order_filled(self, order_id, symbol, side, quantity, price):
        """Log order fill"""
        self.info(f"ORDER_FILLED: {order_id} - {side} {quantity} {symbol} at {price}")
    
    def order_failed(self, order_type, symbol, error):
        """Log order failure"""
        self.error(f"ORDER_FAILED: {order_type} - {symbol} - Error: {error}")


# Global logger instance
logger = BotLogger()