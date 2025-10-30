"""
Stop-Limit order implementation
"""
import sys
from src.client import client
from src.validators import Validator
from src.logger import logger


class StopLimitOrder:
    """Stop-Limit order handler"""
    
    @staticmethod
    def execute(symbol: str, side: str, quantity: float, stop_price: float, limit_price: float):
     
        # Validate inputs
        valid, error_msg = Validator.validate_all(symbol, side, quantity, stop_price)
        if not valid:
            logger.error(f"Validation failed: {error_msg}")
            print(f"❌ Error: {error_msg}")
            return None
        
        valid, error_msg = Validator.validate_price(limit_price)
        if not valid:
            logger.error(f"Validation failed: {error_msg}")
            print(f"❌ Error: {error_msg}")
            return None
        
        # Get current price
        try:
            current_price = client.get_current_price(symbol)
            print(f"💰 Current price: ${current_price:,.2f}")
            print(f"🛑 Stop price: ${stop_price:,.2f}")
            print(f"🎯 Limit price: ${limit_price:,.2f}")
        except Exception as e:
            logger.warning(f"Could not fetch current price: {e}")
        
        # Place stop-limit order
        try:
            print(f"📤 Placing STOP-LIMIT order: {side} {quantity} {symbol}...")
            order = client.place_stop_limit_order(symbol, side.upper(), quantity, stop_price, limit_price)
            
            print(f"✅ Stop-limit order placed successfully!")
            print(f"   Order ID: {order['orderId']}")
            print(f"   Status: {order['status']}")
            print(f"   Side: {order['side']}")
            print(f"   Quantity: {order['origQty']}")
            print(f"   Stop Price: ${order['stopPrice']}")
            print(f"   Limit Price: ${order['price']}")
            
            return order
            
        except Exception as e:
            logger.error(f"Stop-limit order failed: {e}")
            print(f"❌ Order failed: {e}")
            return None


def main():
    """CLI entry point"""
    if len(sys.argv) < 6:
        print("Usage: python stop_limit.py <SYMBOL> <SIDE> <QUANTITY> <STOP_PRICE> <LIMIT_PRICE>")
        print("Example: python stop_limit.py BTCUSDT SELL 0.01 51000 50900")
        sys.exit(1)
    
    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    quantity = float(sys.argv[3])
    stop_price = float(sys.argv[4])
    limit_price = float(sys.argv[5])
    
    print("=" * 60)
    print("BINANCE FUTURES - STOP-LIMIT ORDER")
    print("=" * 60)
    
    StopLimitOrder.execute(symbol, side, quantity, stop_price, limit_price)


if __name__ == "__main__":
    main()