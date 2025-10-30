"""
Market order implementation
"""
import sys
from src.client import client
from src.validators import Validator
from src.logger import logger


class MarketOrder:
    """Market order handler"""
    
    @staticmethod
    def execute(symbol: str, side: str, quantity: float):
    
        # Validate inputs
        valid, error_msg = Validator.validate_all(symbol, side, quantity)
        if not valid:
            logger.error(f"Validation failed: {error_msg}")
            print(f"❌ Error: {error_msg}")
            return None
        
        # Get current price for reference
        try:
            current_price = client.get_current_price(symbol)
            logger.info(f"Current price for {symbol}: {current_price}")
            print(f"💰 Current price: ${current_price:,.2f}")
        except Exception as e:
            logger.warning(f"Could not fetch current price: {e}")
        
        # Place market order
        try:
            print(f"📤 Placing MARKET order: {side} {quantity} {symbol}...")
            order = client.place_market_order(symbol, side.upper(), quantity)
            
            print(f"✅ Market order placed successfully!")
            print(f"   Order ID: {order['orderId']}")
            print(f"   Status: {order['status']}")
            print(f"   Side: {order['side']}")
            print(f"   Quantity: {order['origQty']}")
            
            return order
            
        except Exception as e:
            logger.error(f"Market order failed: {e}")
            print(f"❌ Order failed: {e}")
            return None


def main():
    """CLI entry point for market orders"""
    if len(sys.argv) < 4:
        print("Usage: python market_orders.py <SYMBOL> <SIDE> <QUANTITY>")
        print("Example: python market_orders.py BTCUSDT BUY 0.01")
        sys.exit(1)
    
    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    quantity = float(sys.argv[3])
    
    print("=" * 60)
    print("BINANCE FUTURES - MARKET ORDER")
    print("=" * 60)
    
    MarketOrder.execute(symbol, side, quantity)


if __name__ == "__main__":
    main()