
import sys
import time
from src.client import client
from src.validators import Validator
from src.logger import logger


class GridStrategy:
    """Grid trading strategy handler"""
    
    @staticmethod
    def execute(symbol: str, lower_price: float, upper_price: float, grids: int, quantity_per_grid: float):
     
        # Validate inputs
        if grids < 2:
            print("❌ Number of grids must be at least 2")
            return None
        
        if lower_price >= upper_price:
            print("❌ Lower price must be less than upper price")
            return None
        
        valid, error_msg = Validator.validate_symbol(symbol)
        if not valid:
            print(f"❌ {error_msg}")
            return None
        
        valid, error_msg = Validator.validate_quantity(quantity_per_grid)
        if not valid:
            print(f"❌ {error_msg}")
            return None
        
        # Get current price
        try:
            current_price = client.get_current_price(symbol)
            print(f"💰 Current price: ${current_price:,.2f}")
        except Exception as e:
            logger.error(f"Failed to get current price: {e}")
            return None
        
        # Check if current price is within grid range
        if not (lower_price <= current_price <= upper_price):
            print(f"⚠️ Warning: Current price ${current_price:,.2f} is outside grid range")
            print(f"   Grid range: ${lower_price:,.2f} - ${upper_price:,.2f}")
            response = input("Continue anyway? (y/n): ")
            if response.lower() != 'y':
                print("❌ Grid setup cancelled")
                return None
        
        # Calculate grid levels
        price_step = (upper_price - lower_price) / (grids - 1)
        grid_levels = [lower_price + i * price_step for i in range(grids)]
        
        print(f"📊 Grid Strategy Details:")
        print(f"   Symbol: {symbol}")
        print(f"   Range: ${lower_price:,.2f} - ${upper_price:,.2f}")
        print(f"   Number of grids: {grids}")
        print(f"   Price step: ${price_step:,.2f}")
        print(f"   Quantity per grid: {quantity_per_grid}")
        print(f"📐 Grid Levels:")
        for i, level in enumerate(grid_levels):
            status = "🔵 CURRENT" if abs(level - current_price) < price_step/2 else ""
            print(f"   Level {i+1}: ${level:,.2f} {status}")
        
        print(f"⚠️ Total capital required: ~${len(grid_levels) * quantity_per_grid * current_price:,.2f}")
        print(f"   This will place {grids} buy orders below current price")
        print(f"   and {grids} sell orders above current price")
        
        response = input("Proceed with grid setup? (y/n): ")
        if response.lower() != 'y':
            print("❌ Grid setup cancelled")
            return None
        
        buy_orders = []
        sell_orders = []
        
        # Place grid orders
        print(f"📤 Placing grid orders...")
        
        for i, price in enumerate(grid_levels):
            try:
                if price < current_price:
                    # Place buy order below current price
                    print(f"   [{i+1}/{grids}] BUY limit @ ${price:,.2f}...", end=" ")
                    order = client.place_limit_order(symbol, 'BUY', quantity_per_grid, price)
                    buy_orders.append(order)
                    print(f"✅ Order ID: {order['orderId']}")
                    
                elif price > current_price:
                    # Place sell order above current price
                    print(f"   [{i+1}/{grids}] SELL limit @ ${price:,.2f}...", end=" ")
                    order = client.place_limit_order(symbol, 'SELL', quantity_per_grid, price)
                    sell_orders.append(order)
                    print(f"✅ Order ID: {order['orderId']}")
                
                # Small delay to avoid rate limiting
                time.sleep(0.2)
                
            except Exception as e:
                logger.error(f"Failed to place grid order at ${price}: {e}")
                print(f"❌ Failed: {e}")
                continue
        
        # Summary
        print("=" * 60)
        print("GRID STRATEGY SUMMARY")
        print("=" * 60)
        print(f"✅ Buy orders placed: {len(buy_orders)}")
        print(f"✅ Sell orders placed: {len(sell_orders)}")
        print(f"Total orders: {len(buy_orders) + len(sell_orders)}/{grids}")
        
        print(f"📋 Buy Orders (below current price):")
        for order in buy_orders:
            print(f"   ID {order['orderId']}: BUY {order['origQty']} @ ${order['price']}")
        
        print(f"📋 Sell Orders (above current price):")
        for order in sell_orders:
            print(f"   ID {order['orderId']}: SELL {order['origQty']} @ ${order['price']}")
        
        print(f"💡 Tip: Monitor your orders and adjust the grid as market conditions change")
        
        logger.info(f"Grid strategy deployed for {symbol}: {len(buy_orders)} buys, {len(sell_orders)} sells")
        
        return {
            'buy_orders': buy_orders,
            'sell_orders': sell_orders,
            'grid_levels': grid_levels
        }


def main():
    """CLI entry point"""
    if len(sys.argv) < 6:
        print("Usage: python grid.py <SYMBOL> <LOWER_PRICE> <UPPER_PRICE> <GRIDS> <QUANTITY>")
        print("Example: python grid.py BTCUSDT 48000 52000 10 0.01")
        print("(Creates 10 grid levels between $48k-$52k with 0.01 BTC per level)")
        sys.exit(1)
    
    symbol = sys.argv[1].upper()
    lower_price = float(sys.argv[2])
    upper_price = float(sys.argv[3])
    grids = int(sys.argv[4])
    quantity = float(sys.argv[5])
    
    print("=" * 60)
    print("BINANCE FUTURES - GRID TRADING STRATEGY")
    print("=" * 60)
    print()
    
    GridStrategy.execute(symbol, lower_price, upper_price, grids, quantity)


if __name__ == "__main__":
    main()