Binance Futures Trading Bot
A simple CLI-based trading bot for Binance USDT-M Futures with support for multiple order types.
Features
Basic Orders:

* Market Orders (instant execution)
* Limit Orders (execute at specific price)

Advanced Orders:

* Stop-Limit Orders (trigger at stop price)
* OCO Orders (take profit + stop loss)
* TWAP Orders (split large orders over time)
* Grid Trading (automated buy/sell in range)

Installation
1. Install Python 3.8+
Download from python.org
2. Clone Repository
bashDownloadCopy codegit clone https://github.com/yourusername/binance-futures-bot.git
cd binance-futures-bot
3. Create Virtual Environment
bashDownloadCopy code# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
4. Install Dependencies
bashDownloadCopy codepip install -r requirements.txt
5. Setup API Keys
Create .env file:
bashDownloadCopy codecp .env.example .env
Edit .env with your credentials:
envDownloadCopy codeBINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
BINANCE_TESTNET=True
Get API Keys:

* Testnet: https://testnet.binancefuture.com/
* Mainnet: https://www.binance.com/ → API Management

Usage
Interactive Mode (Easy)
bashDownloadCopy codepython src/main.py
This opens a menu where you can select different order types.
Command Line Mode
Market Order:
bashDownloadCopy codepython src/market_orders.py BTCUSDT BUY 0.01
Limit Order:
bashDownloadCopy codepython src/limit_orders.py BTCUSDT BUY 0.01 50000
Stop-Limit Order:
bashDownloadCopy codepython src/advanced/stop_limit.py BTCUSDT SELL 0.01 49000 48900
OCO Order:
bashDownloadCopy codepython src/advanced/oco.py BTCUSDT BUY 0.01 52000 48000
TWAP Order:
bashDownloadCopy code# Buy 0.1 BTC over 300 seconds in 10 intervals
python src/advanced/twap.py BTCUSDT BUY 0.1 10 300
Grid Trading:
bashDownloadCopy code# 10 grid levels between $48k-$52k
python src/advanced/grid.py BTCUSDT 48000 52000 10 0.01
Project Structure
binance-futures-bot/
├── src/
│   ├── config.py              # Configuration
│   ├── client.py              # API client
│   ├── validators.py          # Input validation
│   ├── logger.py              # Logging
│   ├── market_orders.py       # Market orders
│   ├── limit_orders.py        # Limit orders
│   ├── main.py                # Main app
│   ├── advanced/
│   │   ├── stop_limit.py      # Stop-limit orders
│   │   ├── oco.py             # OCO orders
│   │   ├── twap.py            # TWAP strategy
│   │   └── grid.py            # Grid trading
│   └── ui/
│       └── cli_interface.py   # Interactive CLI
├── tests/
│   └── test_orders.py         # Unit tests
├── logs/
│   └── bot.log                # Application logs
├── .env                       # API credentials (create this)
├── .env.example               # Template
├── requirements.txt           # Dependencies
└── README.md                  # This file

Testing
bashDownloadCopy code# Run tests
pytest tests/

# With coverage
pytest tests/ --cov=src
Troubleshooting
API Error:

* Check .env file has correct API keys
* Verify API key permissions include Futures

Insufficient Balance:

* Transfer funds to Futures wallet
* For testnet: Request test funds from website

Module Not Found:

* Activate virtual environment
* Run pip install -r requirements.txt

Order Not Filling:

* Limit orders only fill when price is reached
* Check order status in logs or interactive menu

Important Notes
⚠️ Always test on testnet first (set BINANCE_TESTNET=True)
⚠️ Never commit .env file (contains sensitive keys)
⚠️ Set API restrictions (disable withdrawals, enable IP whitelist)
⚠️ Start with small amounts when using real funds
Logs
All actions are logged to logs/bot.log:

* Order placements
* Executions
* Errors with stack traces
* API responses

Dependencies

* python-binance - Binance API wrapper
* python-dotenv - Environment variables
* colorama - Colored terminal output
* tabulate - Table formatting
* pytest - Testing

License
MIT License
Disclaimer
This bot is for educational purposes only.

* Trading involves risk of loss
* Test thoroughly before using real funds
* Not financial advice
* Authors not responsible for losses

Support

* Issues: GitHub Issues
* Documentation: Binance API Docs


Made with Python 🐍
