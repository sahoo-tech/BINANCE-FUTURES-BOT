"""
Limit order implementation
"""
import sys
from src.client import client
from src.validators import Validator
from src.logger import logger


class LimitOrder:
    """Limit order handler"""
    
    @staticmethod
    def execute(symbol: str, side: str, quantity: float, price: float, time_in_force: str = 'GTC'):
     
        # Validate inputs
        valid, error_msg = Validator.validate_all(symbol, side, quantity, price)
        if not valid:
            logger.error(f"Validation failed: {error_msg}")
            print(f"❌ Error: {error_msg}")
            return None
        
        # Get current price for reference
        try:
            current_price = client.get_current_price(symbol)
            logger.info(f"Current price for {symbol}: {current_price}")
            print(f"💰 Current price: ${current_price:,.2f}")
            print(f"🎯 Limit price: ${price:,.2f}")
            
            # Calculate difference
            diff_pct = ((price - current_price) / current_price) * 100
            print(f"📊 Difference: {diff_pct:+.2f}%")
            
        except Exception as e:
            logger.warning(f"Could not fetch current price: {e}")
        
        # Place limit order
        try:
            print(f"📤 Placing LIMIT order: {side} {quantity} {symbol} at ${price}...")
            order = client.place_limit_order(symbol, side.upper(), quantity, price, time_in_force)
            
            print(f"✅ Limit order placed successfully!")
            print(f"   Order ID: {order['orderId']}")
            print(f"   Status: {order['status']}")
            print(f"   Side: {order['side']}")
            print(f"   Quantity: {order['origQty']}")
            print(f"   Price: ${order['price']}")
            print(f"   Time in Force: {order['timeInForce']}")
            
            return order
            
        except Exception as e:
            logger.error(f"Limit order failed: {e}")
            print(f"❌ Order failed: {e}")
            return None


def main():
    """CLI entry point for limit orders"""
    if len(sys.argv) < 5:
        print("Usage: python limit_orders.py <SYMBOL> <SIDE> <QUANTITY> <PRICE> [TIME_IN_FORCE]")
        print("Example: python limit_orders.py BTCUSDT BUY 0.01 50000")
        print("Time in Force: GTC (default), IOC, FOK")
        sys.exit(1)
    
    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    quantity = float(sys.argv[3])
    price = float(sys.argv[4])
    time_in_force = sys.argv[5].upper() if len(sys.argv) > 5 else 'GTC'
    
    print("=" * 60)
    print("BINANCE FUTURES - LIMIT ORDER")
    print("=" * 60)
    
    LimitOrder.execute(symbol, side, quantity, price, time_in_force)


if __name__ == "__main__":
    main()