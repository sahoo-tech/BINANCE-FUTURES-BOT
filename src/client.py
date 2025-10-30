"""
Binance Futures API client wrapper
"""
from binance.client import Client
from binance.exceptions import BinanceAPIException
from src.config import Config
from src.logger import logger
import time


class BinanceFuturesClient:
    """Wrapper for Binance Futures API"""
    
    def __init__(self):
        """Initialize Binance client"""
        self.client = Client(
            Config.API_KEY,
            Config.API_SECRET,
            testnet=Config.TESTNET
        )
        self.client.API_URL = Config.BASE_URL
        logger.info(f"Initialized Binance client (Testnet: {Config.TESTNET})")
    
    def get_symbol_info(self, symbol: str):
        """Get symbol information"""
        try:
            exchange_info = self.client.futures_exchange_info()
            for s in exchange_info['symbols']:
                if s['symbol'] == symbol:
                    return s
            return None
        except BinanceAPIException as e:
            logger.error(f"Failed to get symbol info: {e}")
            return None
    
    def get_current_price(self, symbol: str) -> float:
        """Get current market price"""
        try:
            ticker = self.client.futures_symbol_ticker(symbol=symbol)
            return float(ticker['price'])
        except BinanceAPIException as e:
            logger.error(f"Failed to get price for {symbol}: {e}")
            raise
    
    def set_leverage(self, symbol: str, leverage: int):
        """Set leverage for symbol"""
        try:
            response = self.client.futures_change_leverage(
                symbol=symbol,
                leverage=leverage
            )
            logger.info(f"Set leverage for {symbol} to {leverage}x")
            return response
        except BinanceAPIException as e:
            logger.warning(f"Failed to set leverage: {e}")
            return None
    
    def place_market_order(self, symbol: str, side: str, quantity: float):
        """Place market order"""
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity
            )
            logger.order_placed('MARKET', symbol, side, quantity)
            return order
        except BinanceAPIException as e:
            logger.order_failed('MARKET', symbol, str(e))
            raise
    
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float, time_in_force: str = 'GTC'):
        """Place limit order"""
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                quantity=quantity,
                price=price,
                timeInForce=time_in_force
            )
            logger.order_placed('LIMIT', symbol, side, quantity, price)
            return order
        except BinanceAPIException as e:
            logger.order_failed('LIMIT', symbol, str(e))
            raise
    
    def place_stop_limit_order(self, symbol: str, side: str, quantity: float, 
                               stop_price: float, limit_price: float):
        """Place stop-limit order"""
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='STOP',
                quantity=quantity,
                price=limit_price,
                stopPrice=stop_price,
                timeInForce='GTC'
            )
            logger.order_placed('STOP_LIMIT', symbol, side, quantity, limit_price)
            return order
        except BinanceAPIException as e:
            logger.order_failed('STOP_LIMIT', symbol, str(e))
            raise
    
    def cancel_order(self, symbol: str, order_id: int):
        """Cancel an order"""
        try:
            result = self.client.futures_cancel_order(
                symbol=symbol,
                orderId=order_id
            )
            logger.info(f"Cancelled order {order_id} for {symbol}")
            return result
        except BinanceAPIException as e:
            logger.error(f"Failed to cancel order {order_id}: {e}")
            raise
    
    def get_order_status(self, symbol: str, order_id: int):
        """Get order status"""
        try:
            order = self.client.futures_get_order(
                symbol=symbol,
                orderId=order_id
            )
            return order
        except BinanceAPIException as e:
            logger.error(f"Failed to get order status: {e}")
            raise
    
    def get_account_balance(self):
        """Get account balance"""
        try:
            account = self.client.futures_account()
            return account
        except BinanceAPIException as e:
            logger.error(f"Failed to get account balance: {e}")
            raise
    
    def get_open_orders(self, symbol: str = None):
        """Get open orders"""
        try:
            if symbol:
                orders = self.client.futures_get_open_orders(symbol=symbol)
            else:
                orders = self.client.futures_get_open_orders()
            return orders
        except BinanceAPIException as e:
            logger.error(f"Failed to get open orders: {e}")
            raise


# Global client instance
client = BinanceFuturesClient()