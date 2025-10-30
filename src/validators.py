"""
Input validation utilities
"""
import re
from typing import Tuple


class Validator:
    """Input validation for trading parameters"""
    
    @staticmethod
    def validate_symbol(symbol: str) -> Tuple[bool, str]:
     
        if not symbol:
            return False, "Symbol cannot be empty"
        
        # Symbol should be uppercase and end with USDT for USDT-M futures
        if not symbol.isupper():
            return False, "Symbol must be uppercase"
        
        if not symbol.endswith('USDT'):
            return False, "Only USDT-M futures are supported (symbol must end with USDT)"
        
        # Check for valid characters
        if not re.match(r'^[A-Z0-9]+USDT$', symbol):
            return False, "Invalid symbol format"
        
        return True, ""
    
    @staticmethod
    def validate_side(side: str) -> Tuple[bool, str]:
        """
        Validate order side
        
        Args:
            side: Order side (BUY or SELL)
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        side = side.upper()
        if side not in ['BUY', 'SELL']:
            return False, "Side must be BUY or SELL"
        return True, ""
    
    @staticmethod
    def validate_quantity(quantity: float) -> Tuple[bool, str]:
    
        try:
            qty = float(quantity)
            if qty <= 0:
                return False, "Quantity must be greater than 0"
            if qty > 100000:
                return False, "Quantity too large"
            return True, ""
        except (ValueError, TypeError):
            return False, "Quantity must be a valid number"
    
    @staticmethod
    def validate_price(price: float) -> Tuple[bool, str]:
   
        try:
            p = float(price)
            if p <= 0:
                return False, "Price must be greater than 0"
            return True, ""
        except (ValueError, TypeError):
            return False, "Price must be a valid number"
    
    @staticmethod
    def validate_all(symbol: str, side: str, quantity: float, price: float = None) -> Tuple[bool, str]:
        
        valid, msg = Validator.validate_symbol(symbol)
        if not valid:
            return False, msg
        
        valid, msg = Validator.validate_side(side)
        if not valid:
            return False, msg
        
        valid, msg = Validator.validate_quantity(quantity)
        if not valid:
            return False, msg
        
        if price is not None:
            valid, msg = Validator.validate_price(price)
            if not valid:
                return False, msg
        
        return True, ""