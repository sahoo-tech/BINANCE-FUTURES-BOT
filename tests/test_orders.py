"""
Unit tests for order functionality
"""
import pytest
from src.validators import Validator


class TestValidators:
    """Test input validators"""
    
    def test_validate_symbol_valid(self):
        """Test valid symbol validation"""
        valid, msg = Validator.validate_symbol("BTCUSDT")
        assert valid is True
        assert msg == ""
    
    def test_validate_symbol_lowercase(self):
        """Test lowercase symbol"""
        valid, msg = Validator.validate_symbol("btcusdt")
        assert valid is False
        assert "uppercase" in msg.lower()
    
    def test_validate_symbol_no_usdt(self):
        """Test symbol without USDT"""
        valid, msg = Validator.validate_symbol("BTCBUSD")
        assert valid is False
        assert "USDT" in msg
    
    def test_validate_symbol_empty(self):
        """Test empty symbol"""
        valid, msg = Validator.validate_symbol("")
        assert valid is False
        assert "empty" in msg.lower()
    
    def test_validate_side_valid(self):
        """Test valid side validation"""
        valid, msg = Validator.validate_side("BUY")
        assert valid is True
        
        valid, msg = Validator.validate_side("SELL")
        assert valid is True
    
    def test_validate_side_invalid(self):
        """Test invalid side"""
        valid, msg = Validator.validate_side("HOLD")
        assert valid is False
    
    def test_validate_quantity_valid(self):
        """Test valid quantity"""
        valid, msg = Validator.validate_quantity(0.01)
        assert valid is True
    
    def test_validate_quantity_zero(self):
        """Test zero quantity"""
        valid, msg = Validator.validate_quantity(0)
        assert valid is False
        assert "greater than 0" in msg
    
    def test_validate_quantity_negative(self):
        """Test negative quantity"""
        valid, msg = Validator.validate_quantity(-1)
        assert valid is False
    
    def test_validate_price_valid(self):
        """Test valid price"""
        valid, msg = Validator.validate_price(50000.50)
        assert valid is True
    
    def test_validate_price_zero(self):
        """Test zero price"""
        valid, msg = Validator.validate_price(0)
        assert valid is False
    
    def test_validate_all_valid(self):
        """Test all parameters valid"""
        valid, msg = Validator.validate_all("BTCUSDT", "BUY", 0.01, 50000)
        assert valid is True
        assert msg == ""
    
    def test_validate_all_invalid_symbol(self):
        """Test all parameters with invalid symbol"""
        valid, msg = Validator.validate_all("btc", "BUY", 0.01, 50000)
        assert valid is False