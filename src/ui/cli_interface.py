"""
Enhanced CLI Interface for Binance Futures Bot
"""
import sys
from colorama import init, Fore, Style
from tabulate import tabulate
from src.client import client
from src.market_orders import MarketOrder
from src.limit_orders import LimitOrder
from src.advanced.stop_limit import StopLimitOrder
from src.advanced.oco import OCOOrder
from src.advanced.twap import TWAPOrder
from src.advanced.grid import GridStrategy
from src.logger import logger

# Initialize colorama
init(autoreset=True)


class CLIInterface:
    """Enhanced CLI interface with menus and better UX"""
    
    @staticmethod
    def print_header():
        """Print application header"""
        print(Fore.CYAN + Style.BRIGHT + "" + "=" * 70)
        print(Fore.CYAN + Style.BRIGHT + "    BINANCE FUTURES TRADING BOT")
        print(Fore.CYAN + Style.BRIGHT + "    Advanced Order Management System")
        print(Fore.CYAN + Style.BRIGHT + "=" * 70 + Style.RESET_ALL)
    
    @staticmethod
    def print_menu():
        """Print main menu"""
        menu_items = [
            ["1", "Market Order", "Execute at current market price"],
            ["2", "Limit Order", "Execute at specified price"],
            ["3", "Stop-Limit Order", "Trigger limit order at stop price"],
            ["4", "OCO Order", "One-Cancels-the-Other (TP + SL)"],
            ["5", "TWAP Order", "Time-Weighted Average Price"],
            ["6", "Grid Strategy", "Automated grid trading"],
            ["7", "View Account", "Check balance and positions"],
            ["8", "View Open Orders", "List all open orders"],
            ["9", "Cancel Order", "Cancel a specific order"],
            ["0", "Exit", "Exit the application"]
        ]
        
        print("" + Fore.YELLOW + Style.BRIGHT + "MAIN MENU" + Style.RESET_ALL)
        print(tabulate(menu_items, headers=["Option", "Order Type", "Description"], tablefmt="grid"))
    
    @staticmethod
    def get_input(prompt, input_type=str, default=None):
        """Get validated input from user"""
        while True:
            try:
                user_input = input(f"{Fore.GREEN}{prompt}{Style.RESET_ALL}")
                if not user_input and default is not None:
                    return default
                return input_type(user_input)
            except ValueError:
                print(f"{Fore.RED}Invalid input. Please try again.{Style.RESET_ALL}")
    
    @staticmethod
    def market_order_menu():
        """Market order interface"""
        print(f"\n{Fore.CYAN}=== MARKET ORDER ==={Style.RESET_ALL}")
        symbol = CLIInterface.get_input("Enter symbol (e.g., BTCUSDT): ", str).upper()
        side = CLIInterface.get_input("Enter side (BUY/SELL): ", str).upper()
        quantity = CLIInterface.get_input("Enter quantity: ", float)
        
        print(f"{Fore.YELLOW}Confirm Market Order:{Style.RESET_ALL}")
        print(f"  Symbol: {symbol}")
        print(f"  Side: {side}")
        print(f"  Quantity: {quantity}")
        
        confirm = CLIInterface.get_input("\nProceed? (y/n): ", str).lower()
        if confirm == 'y':
            MarketOrder.execute(symbol, side, quantity)
    
    @staticmethod
    def limit_order_menu():
        """Limit order interface"""
        print(f"\n{Fore.CYAN}=== LIMIT ORDER ==={Style.RESET_ALL}")
        symbol = CLIInterface.get_input("Enter symbol (e.g., BTCUSDT): ", str).upper()
        side = CLIInterface.get_input("Enter side (BUY/SELL): ", str).upper()
        quantity = CLIInterface.get_input("Enter quantity: ", float)
        price = CLIInterface.get_input("Enter limit price: ", float)
        
        print(f"\n{Fore.YELLOW}Confirm Limit Order:{Style.RESET_ALL}")
        print(f"  Symbol: {symbol}")
        print(f"  Side: {side}")
        print(f"  Quantity: {quantity}")
        print(f"  Price: ${price:,.2f}")
        
        confirm = CLIInterface.get_input("\nProceed? (y/n): ", str).lower()
        if confirm == 'y':
            LimitOrder.execute(symbol, side, quantity, price)
    
    @staticmethod
    def stop_limit_menu():
        """Stop-limit order interface"""
        print(f"\n{Fore.CYAN}=== STOP-LIMIT ORDER ==={Style.RESET_ALL}")
        symbol = CLIInterface.get_input("Enter symbol (e.g., BTCUSDT): ", str).upper()
        side = CLIInterface.get_input("Enter side (BUY/SELL): ", str).upper()
        quantity = CLIInterface.get_input("Enter quantity: ", float)
        stop_price = CLIInterface.get_input("Enter stop price (trigger): ", float)
        limit_price = CLIInterface.get_input("Enter limit price: ", float)
        
        print(f"\n{Fore.YELLOW}Confirm Stop-Limit Order:{Style.RESET_ALL}")
        print(f"  Symbol: {symbol}")
        print(f"  Side: {side}")
        print(f"  Quantity: {quantity}")
        print(f"  Stop Price: ${stop_price:,.2f}")
        print(f"  Limit Price: ${limit_price:,.2f}")
        
        confirm = CLIInterface.get_input("\nProceed? (y/n): ", str).lower()
        if confirm == 'y':
            StopLimitOrder.execute(symbol, side, quantity, stop_price, limit_price)
    
    @staticmethod
    def oco_menu():
        """OCO order interface"""
        print(f"\n{Fore.CYAN}=== OCO ORDER (Take Profit + Stop Loss) ==={Style.RESET_ALL}")
        symbol = CLIInterface.get_input("Enter symbol (e.g., BTCUSDT): ", str).upper()
        side = CLIInterface.get_input("Enter entry side (BUY/SELL): ", str).upper()
        quantity = CLIInterface.get_input("Enter quantity: ", float)
        take_profit = CLIInterface.get_input("Enter take profit price: ", float)
        stop_loss = CLIInterface.get_input("Enter stop loss price: ", float)
        
        print(f"\n{Fore.YELLOW}Confirm OCO Order:{Style.RESET_ALL}")
        print(f"  Symbol: {symbol}")
        print(f"  Entry Side: {side}")
        print(f"  Quantity: {quantity}")
        print(f"  Take Profit: ${take_profit:,.2f}")
        print(f"  Stop Loss: ${stop_loss:,.2f}")
        
        confirm = CLIInterface.get_input("\nProceed? (y/n): ", str).lower()
        if confirm == 'y':
            OCOOrder.execute(symbol, side, quantity, take_profit, stop_loss)
    
    @staticmethod
    def twap_menu():
        """TWAP order interface"""
        print(f"\n{Fore.CYAN}=== TWAP ORDER ==={Style.RESET_ALL}")
        symbol = CLIInterface.get_input("Enter symbol (e.g., BTCUSDT): ", str).upper()
        side = CLIInterface.get_input("Enter side (BUY/SELL): ", str).upper()
        quantity = CLIInterface.get_input("Enter total quantity: ", float)
        intervals = CLIInterface.get_input("Enter number of intervals: ", int)
        duration = CLIInterface.get_input("Enter duration (seconds): ", int)
        
        print(f"\n{Fore.YELLOW}Confirm TWAP Order:{Style.RESET_ALL}")
        print(f"  Symbol: {symbol}")
        print(f"  Side: {side}")
        print(f"  Total Quantity: {quantity}")
        print(f"  Intervals: {intervals}")
        print(f"  Duration: {duration}s ({duration/60:.1f} minutes)")
        print(f"  Quantity per interval: {quantity/intervals:.6f}")
        
        confirm = CLIInterface.get_input("\nProceed? (y/n): ", str).lower()
        if confirm == 'y':
            TWAPOrder.execute(symbol, side, quantity, intervals, duration)
    
    @staticmethod
    def grid_menu():
        """Grid strategy interface"""
        print(f"\n{Fore.CYAN}=== GRID TRADING STRATEGY ==={Style.RESET_ALL}")
        symbol = CLIInterface.get_input("Enter symbol (e.g., BTCUSDT): ", str).upper()
        lower_price = CLIInterface.get_input("Enter lower price bound: ", float)
        upper_price = CLIInterface.get_input("Enter upper price bound: ", float)
        grids = CLIInterface.get_input("Enter number of grid levels: ", int)
        quantity = CLIInterface.get_input("Enter quantity per grid: ", float)
        
        print(f"\n{Fore.YELLOW}Confirm Grid Strategy:{Style.RESET_ALL}")
        print(f"  Symbol: {symbol}")
        print(f"  Price Range: ${lower_price:,.2f} - ${upper_price:,.2f}")
        print(f"  Grid Levels: {grids}")
        print(f"  Quantity per Level: {quantity}")
        
        GridStrategy.execute(symbol, lower_price, upper_price, grids, quantity)
    
    @staticmethod
    def view_account():
        """View account information"""
        print(f"\n{Fore.CYAN}=== ACCOUNT INFORMATION ==={Style.RESET_ALL}")
        try:
            account = client.get_account_balance()
            
            # Extract balance information
            balances = []
            for asset in account.get('assets', []):
                balance = float(asset['walletBalance'])
                if balance > 0:
                    balances.append([
                        asset['asset'],
                        f"${balance:,.2f}",
                        f"${float(asset['availableBalance']):,.2f}",
                        f"${float(asset['unrealizedProfit']):,.2f}"
                    ])
            
            if balances:
                print(tabulate(balances, 
                    headers=['Asset', 'Wallet Balance', 'Available', 'Unrealized PnL'],
                    tablefmt='grid'))
            else:
                print(f"{Fore.YELLOW}No balance found.{Style.RESET_ALL}")
            
            # Show positions
            positions = []
            for pos in account.get('positions', []):
                pos_amt = float(pos['positionAmt'])
                if pos_amt != 0:
                    positions.append([
                        pos['symbol'],
                        pos_amt,
                        f"${float(pos['entryPrice']):,.2f}",
                        f"${float(pos['unrealizedProfit']):,.2f}",
                        pos['leverage']
                    ])
            
            if positions:
                print(f"\n{Fore.YELLOW}Open Positions:{Style.RESET_ALL}")
                print(tabulate(positions,
                    headers=['Symbol', 'Amount', 'Entry Price', 'Unrealized PnL', 'Leverage'],
                    tablefmt='grid'))
            else:
                print(f"\n{Fore.YELLOW}No open positions.{Style.RESET_ALL}")
                
        except Exception as e:
            print(f"{Fore.RED}Error fetching account info: {e}{Style.RESET_ALL}")
            logger.error(f"Failed to fetch account info: {e}")
    
    @staticmethod
    def view_open_orders():
        """View open orders"""
        print(f"\n{Fore.CYAN}=== OPEN ORDERS ==={Style.RESET_ALL}")
        symbol = CLIInterface.get_input("Enter symbol (or press Enter for all): ", str).upper()
        
        try:
            if symbol:
                orders = client.get_open_orders(symbol)
            else:
                orders = client.get_open_orders()
            
            if orders:
                order_list = []
                for order in orders:
                    order_list.append([
                        order['orderId'],
                        order['symbol'],
                        order['type'],
                        order['side'],
                        order['origQty'],
                        f"${float(order.get('price', 0)):,.2f}",
                        order['status']
                    ])
                
                print(tabulate(order_list,
                    headers=['Order ID', 'Symbol', 'Type', 'Side', 'Quantity', 'Price', 'Status'],
                    tablefmt='grid'))
            else:
                print(f"{Fore.YELLOW}No open orders found.{Style.RESET_ALL}")
                
        except Exception as e:
            print(f"{Fore.RED}Error fetching orders: {e}{Style.RESET_ALL}")
            logger.error(f"Failed to fetch open orders: {e}")
    
    @staticmethod
    def cancel_order_menu():
        """Cancel order interface"""
        print(f"\n{Fore.CYAN}=== CANCEL ORDER ==={Style.RESET_ALL}")
        symbol = CLIInterface.get_input("Enter symbol: ", str).upper()
        order_id = CLIInterface.get_input("Enter order ID: ", int)
        
        confirm = CLIInterface.get_input(f"\nCancel order {order_id} for {symbol}? (y/n): ", str).lower()
        if confirm == 'y':
            try:
                result = client.cancel_order(symbol, order_id)
                print(f"{Fore.GREEN}✅ Order cancelled successfully!{Style.RESET_ALL}")
                print(f"   Order ID: {result['orderId']}")
                print(f"   Status: {result['status']}")
            except Exception as e:
                print(f"{Fore.RED}❌ Failed to cancel order: {e}{Style.RESET_ALL}")
                logger.error(f"Failed to cancel order: {e}")
    
    @staticmethod
    def run():
        """Run the interactive CLI"""
        CLIInterface.print_header()
        
        while True:
            try:
                CLIInterface.print_menu()
                choice = CLIInterface.get_input("\nSelect an option: ", str)
                
                if choice == '1':
                    CLIInterface.market_order_menu()
                elif choice == '2':
                    CLIInterface.limit_order_menu()
                elif choice == '3':
                    CLIInterface.stop_limit_menu()
                elif choice == '4':
                    CLIInterface.oco_menu()
                elif choice == '5':
                    CLIInterface.twap_menu()
                elif choice == '6':
                    CLIInterface.grid_menu()
                elif choice == '7':
                    CLIInterface.view_account()
                elif choice == '8':
                    CLIInterface.view_open_orders()
                elif choice == '9':
                    CLIInterface.cancel_order_menu()
                elif choice == '0':
                    print(f"\n{Fore.CYAN}Thank you for using Binance Futures Bot!{Style.RESET_ALL}")
                    logger.info("Application closed by user")
                    sys.exit(0)
                else:
                    print(f"{Fore.RED}Invalid option. Please try again.{Style.RESET_ALL}")
                
                input(f"\n{Fore.YELLOW}Press Enter to continue...{Style.RESET_ALL}")
                
            except KeyboardInterrupt:
                print(f"\n{Fore.CYAN}Exiting...{Style.RESET_ALL}")
                logger.info("Application interrupted by user")
                sys.exit(0)
            except Exception as e:
                print(f"{Fore.RED}An error occurred: {e}{Style.RESET_ALL}")
                logger.error(f"Unexpected error: {e}")


def main():
    """Entry point for CLI interface"""
    CLIInterface.run()


if __name__ == "__main__":
    main()