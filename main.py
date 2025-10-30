"""
Main entry point for Binance Futures Trading Bot
"""
import sys
from src.ui.cli_interface import CLIInterface
from src.logger import logger
from src.config import Config


def main():
    """Main function"""
    try:
        # Validate configuration
        Config.validate()
        
        logger.info("=" * 60)
        logger.info("Binance Futures Trading Bot Started")
        logger.info(f"Testnet Mode: {Config.TESTNET}")
        logger.info("=" * 60)
        
        # Start CLI interface
        CLIInterface.run()
        
    except ValueError as e:
        print(f"Configuration Error: {e}")
        print("Please create a .env file with your API credentials.")
        print("See .env.example for reference.")
        sys.exit(1)
    except KeyboardInterrupt:
        print("Exiting...")
        logger.info("Application terminated by user")
        sys.exit(0)
    except Exception as e:
        print(f"Fatal error: {e}")
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()