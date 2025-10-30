
import sys
import time
from src.client import client
from src.validators import Validator
from src.logger import logger
from src.config import Config


class TWAPOrder:
    """TWAP order handler"""
    
    @staticmethod
    def execute(symbol: str, side: str, total_quantity: float, intervals: int, duration: int):
       
        # Validate inputs
        valid, error_msg = Validator.validate_all(symbol, side, total_quantity)
        if not valid:
            logger.error(f"Validation failed: {error_msg}")
            print(f"❌ Error: {error_msg}")
            return None
        
        if intervals < 2:
            print("❌ Intervals must be at least 2")
            return None
        
        if duration < intervals:
            print("❌ Duration must be at least equal to intervals")
            return None
        
        # Calculate order parameters
        quantity_per_interval = total_quantity / intervals
        time_between_orders = duration / intervals
        
        print(f"📊 TWAP Strategy Details:")
        print(f"   Total Quantity: {total_quantity}")
        print(f"   Intervals: {intervals}")
        print(f"   Duration: {duration}s ({duration/60:.1f} minutes)")
        print(f"   Quantity per interval: {quantity_per_interval:.6f}")
        print(f"   Time between orders: {time_between_orders:.1f}s")
        print()
        
        orders = []
        
        try:
            current_price = client.get_current_price(symbol)
            print(f"💰 Starting price: ${current_price:,.2f}")
        except Exception as e:
            logger.warning(f"Could not fetch price: {e}")
        
        # Execute orders at intervals
        for i in range(intervals):
            try:
                print(f"📤 [{i+1}/{intervals}] Placing order at {time.strftime('%H:%M:%S')}...")
                
                # Place market order for this interval
                order = client.place_market_order(symbol, side.upper(), quantity_per_interval)
                orders.append(order)
                
                # Get execution price
                exec_price = float(order.get('avgPrice', 0))
                if exec_price > 0:
                    print(f"✅ Order filled at ${exec_price:,.2f}")
                else:
                    print(f"✅ Order placed: ID {order['orderId']}")
                
                # Wait before next order (except for last one)
                if i < intervals - 1:
                    print(f"⏳ Waiting {time_between_orders:.1f}s for next order...")
                    time.sleep(time_between_orders)
                    
            except Exception as e:
                logger.error(f"TWAP interval {i+1} failed: {e}")
                print(f"❌ Order {i+1} failed: {e}")
                continue
        
        # Summary
        print("=" * 60)
        print("TWAP EXECUTION SUMMARY")
        print("=" * 60)
        print(f"Total orders placed: {len(orders)}/{intervals}")
        
        total_executed = sum(float(o.get('executedQty', 0)) for o in orders)
        print(f"Total quantity executed: {total_executed:.6f}/{total_quantity}")
        
        # Calculate average price
        total_cost = 0
        total_qty = 0
        for order in orders:
            if 'avgPrice' in order and order['avgPrice']:
                price = float(order['avgPrice'])
                qty = float(order['executedQty'])
                total_cost += price * qty
                total_qty += qty
        
        if total_qty > 0:
            avg_price = total_cost / total_qty
            print(f"Average execution price: ${avg_price:,.2f}")
        
        try:
            final_price = client.get_current_price(symbol)
            print(f"Final market price: ${final_price:,.2f}")
        except:
            pass
        
        logger.info(f"TWAP completed for {symbol}: {len(orders)}/{intervals} orders executed")
        
        return orders


def main():
    """CLI entry point"""
    if len(sys.argv) < 6:
        print("Usage: python twap.py <SYMBOL> <SIDE> <QUANTITY> <INTERVALS> <DURATION_SEC>")
        print("Example: python twap.py BTCUSDT BUY 0.1 10 300")
        print("         (Buy 0.1 BTC over 300 seconds in 10 equal intervals)")
        sys.exit(1)
    
    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    quantity = float(sys.argv[3])
    intervals = int(sys.argv[4])
    duration = int(sys.argv[5])
    
    print("=" * 60)
    print("BINANCE FUTURES - TWAP ORDER")
    print("=" * 60)
    print()
    
    TWAPOrder.execute(symbol, side, quantity, intervals, duration)


if __name__ == "__main__":
    main()