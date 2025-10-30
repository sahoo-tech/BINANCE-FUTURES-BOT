"""
OCO (One-Cancels-the-Other) order implementation
Note: Binance Futures doesn't directly support OCO, so we simulate it with two orders
"""
import sys
import time
from src.client import client
from src.validators import Validator
from src.logger import logger


class OCOOrder:
    """OCO order handler (simulated with monitoring)"""
    
    @staticmethod
    def execute(symbol: str, side: str, quantity: float, take_profit_price: float, stop_loss_price: float):
      
        # Validate inputs
        valid, error_msg = Validator.validate_all(symbol, side, quantity)
        if not valid:
            logger.error(f"Validation failed: {error_msg}")
            print(f"❌ Error: {error_msg}")
            return None
        
        # Validate prices
        valid, error_msg = Validator.validate_price(take_profit_price)
        if not valid:
            print(f"❌ Invalid take profit price: {error_msg}")
            return None
        
        valid, error_msg = Validator.validate_price(stop_loss_price)
        if not valid:
            print(f"❌ Invalid stop loss price: {error_msg}")
            return None
        
        # Get current price
        try:
            current_price = client.get_current_price(symbol)
            print(f"💰 Current price: ${current_price:,.2f}")
            print(f"🎯 Take Profit: ${take_profit_price:,.2f}")
            print(f"🛑 Stop Loss: ${stop_loss_price:,.2f}")
        except Exception as e:
            logger.warning(f"Could not fetch current price: {e}")
            return None
        
        # Determine exit sides
        exit_side = 'SELL' if side.upper() == 'BUY' else 'BUY'

        # Validate price logic relative to current price
        if exit_side == 'SELL': # Exiting a long position
            if take_profit_price <= current_price:
                print(f"❌ Error: Take Profit price (${take_profit_price}) must be above the current price (${current_price}).")
                return None
            if stop_loss_price >= current_price:
                print(f"❌ Error: Stop Loss price (${stop_loss_price}) must be below the current price (${current_price}).")
                return None
        else: # Exiting a short position
            if take_profit_price >= current_price:
                print(f"❌ Error: Take Profit price (${take_profit_price}) must be below the current price (${current_price}).")
                return None
            if stop_loss_price <= current_price:
                print(f"❌ Error: Stop Loss price (${stop_loss_price}) must be above the current price (${current_price}).")
                return None
        
        # Place take profit limit order
        try:
            print(f"📤 Placing Take Profit order...")
            tp_order = client.place_limit_order(
                symbol, 
                exit_side, 
                quantity, 
                take_profit_price,
                'GTC'
            )
            print(f"✅ Take Profit order placed: ID {tp_order['orderId']}")
        except Exception as e:
            logger.error(f"Take profit order failed: {e}")
            print(f"❌ Take profit order failed: {e}")
            return None
        
        # Get symbol precision
        try:
            symbol_info = client.get_symbol_info(symbol)
            if not symbol_info:
                raise Exception("Could not retrieve symbol info")
            price_precision = symbol_info['pricePrecision']
        except Exception as e:
            logger.error(f"Failed to get symbol precision: {e}")
            print(f"❌ Failed to get symbol precision: {e}")
            # Attempt to cancel the take profit order if we can't proceed
            try:
                client.cancel_order(symbol, tp_order['orderId'])
                print("⚠️ Take profit order cancelled due to symbol info failure")
            except:
                pass
            return None

        # Place stop loss order
        try:
            print(f"📤 Placing Stop Loss order...")
            
            # Calculate and round the limit price for the stop-loss order
            if exit_side == 'SELL':
                limit_price = round(stop_loss_price * 0.99, price_precision)
            else:
                limit_price = round(stop_loss_price * 1.01, price_precision)

            sl_order = client.place_stop_limit_order(
                symbol,
                exit_side,
                quantity,
                stop_loss_price,
                limit_price
            )
            print(f"✅ Stop Loss order placed: ID {sl_order['orderId']}")
        except Exception as e:
            logger.error(f"Stop loss order failed: {e}")
            print(f"❌ Stop loss order failed: {e}")
            # Cancel take profit order if stop loss fails
            try:
                client.cancel_order(symbol, tp_order['orderId'])
                print("⚠️ Take profit order cancelled due to stop loss failure")
            except:
                pass
            return None
        
        print(f"✅ OCO orders placed successfully!")
        print(f"   TP Order ID: {tp_order['orderId']}")
        print(f"   SL Order ID: {sl_order['orderId']}")
        print(f"⚠️ Note: Monitor these orders manually. When one fills, cancel the other.")
        
        logger.info(f"OCO orders placed for {symbol}: TP={tp_order['orderId']}, SL={sl_order['orderId']}")
        
        return {
            'take_profit': tp_order,
            'stop_loss': sl_order
        }


def main():
    """CLI entry point"""
    if len(sys.argv) < 6:
        print("Usage: python oco.py <SYMBOL> <SIDE> <QUANTITY> <TAKE_PROFIT> <STOP_LOSS>")
        print("Example: python oco.py BTCUSDT BUY 0.01 52000 49000")
        print("Note: SIDE is for the entry position (BUY/SELL)")
        sys.exit(1)
    
    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    quantity = float(sys.argv[3])
    take_profit = float(sys.argv[4])
    stop_loss = float(sys.argv[5])
    
    print("=" * 60)
    print("BINANCE FUTURES - OCO ORDER (Take Profit + Stop Loss)")
    print("=" * 60)
    
    OCOOrder.execute(symbol, side, quantity, take_profit, stop_loss)


if __name__ == "__main__":
    main()