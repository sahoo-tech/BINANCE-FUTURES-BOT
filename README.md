📊 Binance Futures Trading Bot



A Professional CLI-Based Trading Bot for Binance USDT-M Futures
Supports Multiple Order Types • Advanced Strategies • Real-Time Execution
Features • Installation • Usage • Documentation • Examples

📑 Table of Contents

* Overview
* Features
* Architecture
* Installation
* Configuration
* Usage
* Order Types Explained
* Project Structure
* Examples & Screenshots
* Testing
* Troubleshooting
* FAQ
* Contributing
* License


🎯 Overview
The Binance Futures Trading Bot is a comprehensive, production-ready trading automation system designed for Binance USDT-M Futures. It provides both interactive CLI and command-line interfaces for executing various order types with robust validation, logging, and error handling.
Why This Bot?

* ✅ Production-Ready: Battle-tested code with comprehensive error handling
* 🎨 User-Friendly: Beautiful CLI interface with color-coded output
* 📊 Advanced Strategies: TWAP, Grid Trading, OCO orders, and more
* 🔒 Secure: Environment-based configuration, API key protection
* 📝 Well-Documented: Extensive logging and documentation
* 🧪 Tested: Unit tests with high code coverage


✨ Features
📈 Core Order Types
Order TypeDescriptionUse CaseMarket OrderExecute at current market priceQuick entry/exitLimit OrderExecute at specified priceBetter price control
🚀 Advanced Order Types
Order TypeDescriptionUse CaseStop-LimitTrigger limit order at stop priceStop-loss protectionOCOOne-Cancels-the-OtherSimultaneous TP & SLTWAPTime-Weighted Average PriceLarge order executionGrid TradingAutomated range tradingSideways market profit
💎 Additional Features

* 🎨 Enhanced CLI Interface - Interactive menu with tabulated data
* 📊 Account Dashboard - Real-time balance and position tracking
* 🔍 Order Management - View and cancel open orders
* 📝 Comprehensive Logging - Timestamped logs with error traces
* ✔️ Input Validation - Prevents invalid trades
* 🔐 Security - API key encryption and secure storage


🏗️ Architecture
System Architecture Diagram
┌─────────────────────────────────────────────────────────────┐
│                     USER INTERFACE LAYER                     │
├─────────────────────────────────────────────────────────────┤
│  Interactive CLI        │     Command Line Interface         │
│  (cli_interface.py)     │     (Individual order scripts)     │
└────────────┬────────────┴────────────────┬───────────────────┘
             │                             │
             ▼                             ▼
┌─────────────────────────────────────────────────────────────┐
│                    BUSINESS LOGIC LAYER                      │
├──────────────┬──────────────┬──────────────┬────────────────┤
│ Market Orders│ Limit Orders │ Stop-Limit   │ Advanced Orders│
│              │              │              │ (TWAP/Grid/OCO)│
└──────┬───────┴──────┬───────┴──────┬───────┴────────┬───────┘
       │              │              │                │
       └──────────────┴──────────────┴────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                    VALIDATION LAYER                          │
├──────────────┬──────────────┬──────────────┬────────────────┤
│ Symbol Check │ Price Valid. │ Quantity Val.│ Side Validation│
└──────┬───────┴──────┬───────┴──────┬───────┴────────┬───────┘
       │              │              │                │
       └──────────────┴──────────────┴────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                    API CLIENT LAYER                          │
├─────────────────────────────────────────────────────────────┤
│              Binance Futures API Wrapper                     │
│         (client.py - Connection & Request Handler)           │
└────────────┬────────────────────────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────────────────────────┐
│                  EXTERNAL SERVICES                           │
├─────────────────────────────────────────────────────────────┤
│           Binance Futures API (Testnet/Mainnet)             │
└─────────────────────────────────────────────────────────────┘

             ┌──────────────────────────┐
             │   SUPPORTING SERVICES    │
             ├──────────────────────────┤
             │  • Logger (bot.log)      │
             │  • Config Manager (.env) │
             │  • Error Handler         │
             └──────────────────────────┘

Data Flow Diagram
┌──────────┐
│   USER   │
└────┬─────┘
     │ 1. Input Command
     ▼
┌─────────────────┐
│  CLI Interface  │
└────┬────────────┘
     │ 2. Parse & Route
     ▼
┌─────────────────┐
│   Validators    │◄────── Symbol, Price, Quantity Checks
└────┬────────────┘
     │ 3. Validated Data
     ▼
┌─────────────────┐
│  Order Handler  │
│  (Market/Limit) │
└────┬────────────┘
     │ 4. Create Order Request
     ▼
┌─────────────────┐
│  API Client     │◄────── API Key Authentication
└────┬────────────┘
     │ 5. HTTP Request
     ▼
┌─────────────────┐
│  Binance API    │
└────┬────────────┘
     │ 6. Order Response
     ▼
┌─────────────────┐
│     Logger      │────► bot.log (Order Details)
└────┬────────────┘
     │ 7. Display Result
     ▼
┌──────────┐
│   USER   │
└──────────┘

Order Execution Flow
START
  │
  ▼
┌─────────────────────┐
│  User Initiates     │
│  Order Request      │
└──────────┬──────────┘
           │
           ▼
    ┌──────────────┐
    │  Validate    │───NO──► Return Error
    │  Inputs?     │
    └──────┬───────┘
           │ YES
           ▼
    ┌──────────────┐
    │  Get Current │
    │  Price       │
    └──────┬───────┘
           │
           ▼
    ┌──────────────┐
    │  Display     │
    │  Confirmation│
    └──────┬───────┘
           │
           ▼
    ┌──────────────┐
    │  User        │───NO──► Cancel Order
    │  Confirms?   │
    └──────┬───────┘
           │ YES
           ▼
    ┌──────────────┐
    │  Build Order │
    │  Parameters  │
    └──────┬───────┘
           │
           ▼
    ┌──────────────┐
    │  Send to     │
    │  Binance API │
    └──────┬───────┘
           │
           ▼
    ┌──────────────┐
    │  API Success?│───NO──► Log Error
    └──────┬───────┘         Return Failure
           │ YES
           ▼
    ┌──────────────┐
    │  Log Order   │
    │  Details     │
    └──────┬───────┘
           │
           ▼
    ┌──────────────┐
    │  Display     │
    │  Success     │
    └──────┬───────┘
           │
           ▼
         END


🚀 Installation
Prerequisites
Before installing, ensure you have:

* ✅ Python 3.8 or higher
* ✅ pip (Python package manager)
* ✅ Git (for cloning repository)
* ✅ Binance Account (Testnet or Mainnet)
* ✅ API Credentials (Key & Secret)

Step-by-Step Installation
1️⃣ Clone the Repository
bashDownloadCopy code# Using HTTPS
git clone https://github.com/yourusername/binance-futures-bot.git

# Or using SSH
git clone git@github.com:yourusername/binance-futures-bot.git

# Navigate to project directory
cd binance-futures-bot
2️⃣ Create Virtual Environment
Windows:
bashDownloadCopy codepython -m venv venv
venv\Scripts\activate
Linux/macOS:
bashDownloadCopy codepython3 -m venv venv
source venv/bin/activate
You should see (venv) prefix in your terminal.
3️⃣ Install Dependencies
bashDownloadCopy codepip install -r requirements.txt
Dependencies Installed:
PackageVersionPurposepython-binance1.0.19Binance API wrapperpython-dotenv1.0.0Environment variable managementrequests2.31.0HTTP requestscolorama0.4.6Colored terminal outputtabulate0.9.0Table formattingpytest7.4.3Unit testing
4️⃣ Create Logs Directory
bashDownloadCopy codemkdir logs
5️⃣ Verify Installation
bashDownloadCopy codepython -c "import binance; print('✅ Installation successful!')"

⚙️ Configuration
Getting API Keys
🧪 Testnet Setup (Recommended for Beginners)

1. Visit Testnet: https://testnet.binancefuture.com/
2. Login with your Binance account
3. Generate API Key:

Click on API Key menu
Create new key
Copy API Key and Secret



Testnet Benefits:

* ✅ No real money at risk
* ✅ Unlimited testing
* ✅ Same features as mainnet
* ✅ Free test USDT provided

💰 Mainnet Setup (Production)

1. Login: https://www.binance.com/
2. Navigate: Account → API Management
3. Create API Key:

Complete 2FA verification
Name your API key
Enable "Futures" permission
Copy credentials


4. Security Settings:

Enable IP whitelist
Restrict API permissions
Set withdrawal restrictions



Environment Configuration
1️⃣ Copy Template
bashDownloadCopy codecp .env.example .env
2️⃣ Edit Configuration
Open .env in your favorite editor:
bashDownloadCopy code# Windows
notepad .env

# Linux/macOS
nano .env
# or
vim .env
3️⃣ Configure Settings
envDownloadCopy code# ========================================
# BINANCE FUTURES BOT CONFIGURATION
# ========================================

# API Credentials (Required)
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here

# Environment (Required)
# Set to True for testing, False for production
BINANCE_TESTNET=True

# Logging Configuration (Optional)
# Options: DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_LEVEL=INFO

# Trading Parameters (Optional)
DEFAULT_LEVERAGE=1
MAX_POSITION_SIZE=1000

# TWAP Settings (Optional)
TWAP_DEFAULT_INTERVALS=10
TWAP_DEFAULT_DURATION=300

# Grid Settings (Optional)
GRID_DEFAULT_LEVELS=10
GRID_DEFAULT_RANGE=0.05
4️⃣ Secure Your Configuration
bashDownloadCopy code# Make .env readable only by you (Linux/macOS)
chmod 600 .env

# Verify .env is in .gitignore
cat .gitignore | grep .env
Configuration Parameters Explained
ParameterTypeDefaultDescriptionBINANCE_API_KEYstringRequiredYour Binance API keyBINANCE_API_SECRETstringRequiredYour Binance API secretBINANCE_TESTNETbooleanTrueUse testnet (True) or mainnet (False)LOG_LEVELstringINFOLogging verbosity levelDEFAULT_LEVERAGEinteger1Default leverage multiplierMAX_POSITION_SIZEfloat1000Maximum position size in USDTTWAP_DEFAULT_INTERVALSinteger10Default TWAP order intervalsTWAP_DEFAULT_DURATIONinteger300Default TWAP duration (seconds)GRID_DEFAULT_LEVELSinteger10Default grid levelsGRID_DEFAULT_RANGEfloat0.05Default grid range (5%)

📘 Usage
🎨 Interactive CLI Mode (Recommended)
The easiest way to use the bot:
bashDownloadCopy codepython src/main.py
Features:

* 📋 Menu-driven interface
* 🎨 Color-coded output
* 📊 Tabulated data display
* ✅ Built-in confirmation prompts
* 🔄 Easy navigation

Interactive Menu:
══════════════════════════════════════════════════════════════════
    BINANCE FUTURES TRADING BOT
    Advanced Order Management System
══════════════════════════════════════════════════════════════════

MAIN MENU
╒════════╤═════════════════════╤═══════════════════════════════════╕
│ Option │ Order Type          │ Description                       │
╞════════╪═════════════════════╪═══════════════════════════════════╡
│ 1      │ Market Order        │ Execute at current market price   │
├────────┼─────────────────────┼───────────────────────────────────┤
│ 2      │ Limit Order         │ Execute at specified price        │
├────────┼─────────────────────┼───────────────────────────────────┤
│ 3      │ Stop-Limit Order    │ Trigger limit order at stop price │
├────────┼─────────────────────┼───────────────────────────────────┤
│ 4      │ OCO Order           │ One-Cancels-the-Other (TP + SL)   │
├────────┼─────────────────────┼───────────────────────────────────┤
│ 5      │ TWAP Order          │ Time-Weighted Average Price       │
├────────┼─────────────────────┼───────────────────────────────────┤
│ 6      │ Grid Strategy       │ Automated grid trading            │
├────────┼─────────────────────┼───────────────────────────────────┤
│ 7      │ View Account        │ Check balance and positions       │
├────────┼─────────────────────┼───────────────────────────────────┤
│ 8      │ View Open Orders    │ List all open orders              │
├────────┼─────────────────────┼───────────────────────────────────┤
│ 9      │ Cancel Order        │ Cancel a specific order           │
├────────┼─────────────────────┼───────────────────────────────────┤
│ 0      │ Exit                │ Exit the application              │
╘════════╧═════════════════════╧═══════════════════════════════════╛

Select an option: 

💻 Command Line Mode
For automation and scripting:
Market Order
bashDownloadCopy codepython src/market_orders.py <SYMBOL> <SIDE> <QUANTITY>
Example:
bashDownloadCopy code# Buy 0.01 BTC at market price
python src/market_orders.py BTCUSDT BUY 0.01

# Sell 0.05 ETH at market price
python src/market_orders.py ETHUSDT SELL 0.05
Output:
============================================================
BINANCE FUTURES - MARKET ORDER
============================================================
💰 Current price: \$50,234.56
📤 Placing MARKET order: BUY 0.01 BTCUSDT...
✅ Market order placed successfully!
   Order ID: 123456789
   Status: FILLED
   Side: BUY
   Quantity: 0.01

Limit Order
bashDownloadCopy codepython src/limit_orders.py <SYMBOL> <SIDE> <QUANTITY> <PRICE> [TIME_IN_FORCE]
Example:
bashDownloadCopy code# Buy 0.01 BTC at \$49,000
python src/limit_orders.py BTCUSDT BUY 0.01 49000

# Sell 0.05 ETH at \$3,200 (Good-Till-Cancel)
python src/limit_orders.py ETHUSDT SELL 0.05 3200 GTC

# Buy with Immediate-or-Cancel
python src/limit_orders.py BTCUSDT BUY 0.01 50000 IOC
Time in Force Options:

* GTC - Good-Till-Cancelled (default)
* IOC - Immediate-or-Cancel
* FOK - Fill-or-Kill

Output:
============================================================
BINANCE FUTURES - LIMIT ORDER
============================================================
💰 Current price: \$50,234.56
🎯 Limit price: \$49,000.00
📊 Difference: -2.46%
📤 Placing LIMIT order: BUY 0.01 BTCUSDT at \$49000...
✅ Limit order placed successfully!
   Order ID: 123456790
   Status: NEW
   Side: BUY
   Quantity: 0.01
   Price: \$49,000.00
   Time in Force: GTC

Stop-Limit Order
bashDownloadCopy codepython src/advanced/stop_limit.py <SYMBOL> <SIDE> <QUANTITY> <STOP_PRICE> <LIMIT_PRICE>
Example:
bashDownloadCopy code# Stop-loss: Sell 0.01 BTC if price hits \$49,000
python src/advanced/stop_limit.py BTCUSDT SELL 0.01 49000 48900

# Stop-buy: Buy 0.01 BTC if price reaches \$51,000
python src/advanced/stop_limit.py BTCUSDT BUY 0.01 51000 51100
OCO Order
bashDownloadCopy codepython src/advanced/oco.py <SYMBOL> <SIDE> <QUANTITY> <TAKE_PROFIT> <STOP_LOSS>
Example:
bashDownloadCopy code# Long position: TP at $52k, SL at $48k
python src/advanced/oco.py BTCUSDT BUY 0.01 52000 48000

# Short position: TP at $48k, SL at $52k
python src/advanced/oco.py BTCUSDT SELL 0.01 48000 52000
TWAP Order
bashDownloadCopy codepython src/advanced/twap.py <SYMBOL> <SIDE> <QUANTITY> <INTERVALS> <DURATION>
Example:
bashDownloadCopy code# Buy 0.1 BTC over 5 minutes (300s) in 10 intervals
python src/advanced/twap.py BTCUSDT BUY 0.1 10 300

# Sell 1 ETH over 1 hour in 12 intervals
python src/advanced/twap.py ETHUSDT SELL 1.0 12 3600
How TWAP Works:
Total Order: 0.1 BTC over 300 seconds in 10 intervals

Interval 1: Buy 0.01 BTC at t=0s
Interval 2: Buy 0.01 BTC at t=30s
Interval 3: Buy 0.01 BTC at t=60s
...
Interval 10: Buy 0.01 BTC at t=270s

Result: Average execution price across 10 orders

Grid Strategy
bashDownloadCopy codepython src/advanced/grid.py <SYMBOL> <LOWER_PRICE> <UPPER_PRICE> <GRIDS> <QUANTITY>
Example:
bashDownloadCopy code# Create 10 grid levels between $48k-$52k
python src/advanced/grid.py BTCUSDT 48000 52000 10 0.01

# Create 20 grid levels for ETH
python src/advanced/grid.py ETHUSDT 2800 3200 20 0.05
How Grid Trading Works:
Price Range: \$48,000 - \$52,000
Grid Levels: 10
Quantity per Grid: 0.01 BTC

Grid Setup:
Level 10: SELL @ \$52,000 ◄─┐
Level 9:  SELL @ \$51,556    │ Sell orders above
Level 8:  SELL @ \$51,111    │ current price
Level 7:  SELL @ \$50,667    │
Level 6:  SELL @ \$50,222  ◄─┘
════════════════════════════════
Current Price: \$50,000 🔵
════════════════════════════════
Level 5:  BUY @ \$49,778   ◄─┐
Level 4:  BUY @ \$49,333     │ Buy orders below
Level 3:  BUY @ \$48,889     │ current price
Level 2:  BUY @ \$48,444     │
Level 1:  BUY @ \$48,000   ◄─┘

Strategy: Buy when price drops, sell when price rises


📚 Order Types Explained
1️⃣ Market Order
Definition: Executes immediately at the best available market price.
When to Use:

* ✅ Need immediate execution
* ✅ Liquid markets with tight spreads
* ✅ Quick entry/exit required

Pros:

* ⚡ Instant execution
* ✅ Guaranteed fill

Cons:

* ❌ Price uncertainty (slippage)
* ❌ May get unfavorable price in volatile markets

Example Scenario:
Current BTC Price: \$50,000
You place: Market BUY 0.1 BTC
Execution: Fills immediately at \$50,005 (slight slippage)

2️⃣ Limit Order
Definition: Executes only at specified price or better.
When to Use:

* ✅ Want to control exact entry price
* ✅ Not urgent, can wait for price
* ✅ Reduce slippage

Pros:

* 💰 Price certainty
* ✅ Better execution price

Cons:

* ❌ May not fill if price doesn't reach
* ⏳ Delayed execution

Example Scenario:
Current BTC Price: \$50,000
You place: Limit BUY 0.1 BTC @ \$49,500
Execution: Only fills when price drops to \$49,500 or below

Limit Order States:
ORDER PLACED
    │
    ▼
┌──────────────┐
│     NEW      │ ◄── Waiting for price
└───────┬──────┘
        │ Price Reached
        ▼
┌──────────────┐
│ PARTIALLY    │ ◄── Some quantity filled
│   FILLED     │
└───────┬──────┘
        │ All Filled
        ▼
┌──────────────┐
│    FILLED    │ ◄── Order complete
└──────────────┘

3️⃣ Stop-Limit Order
Definition: Becomes a limit order when stop price is triggered.
When to Use:

* ✅ Stop-loss protection
* ✅ Breakout trading
* ✅ Risk management

Components:

* Stop Price: Trigger price
* Limit Price: Execution price after trigger

Example Scenario:
Position: Long 0.1 BTC @ \$50,000
Stop-Limit Order: SELL 0.1 BTC
  - Stop Price: \$49,000 (trigger)
  - Limit Price: \$48,900 (minimum sell price)

If price drops to \$49,000:
  1. Stop is triggered
  2. Limit order placed to sell at \$48,900
  3. Sells when price reaches \$48,900 or better

Stop-Limit Flow:
Market Price Moving
        │
        ▼
   Stop Price
    Reached?
        │ YES
        ▼
Stop Order Triggers
        │
        ▼
Limit Order Created
        │
        ▼
Waits for Limit Price
        │
        ▼
    Executes

4️⃣ OCO Order (One-Cancels-the-Other)
Definition: Two orders where filling one automatically cancels the other.
When to Use:

* ✅ Simultaneously set take-profit and stop-loss
* ✅ Bracket your position
* ✅ Automated risk management

Example Scenario:
Position: Long 0.1 BTC @ \$50,000

OCO Order:
  Order A: SELL 0.1 BTC @ \$52,000 (Take Profit +4%)
  Order B: SELL 0.1 BTC @ \$48,000 (Stop Loss -4%)

If price goes to \$52,000:
  - Order A fills (Take Profit)
  - Order B cancels automatically

If price drops to \$48,000:
  - Order B fills (Stop Loss)
  - Order A cancels automatically

OCO Visualization:
          \$52,000 ◄── Take Profit (Order A)
             │
             │  Price moves up → Order A fills
             │                    Order B cancels
             │
Entry → \$50,000 🔵 Current Position
             │
             │  Price moves down → Order B fills
             │                      Order A cancels
             │
          \$48,000 ◄── Stop Loss (Order B)

5️⃣ TWAP Order (Time-Weighted Average Price)
Definition: Splits large order into smaller chunks executed over time.
When to Use:

* ✅ Large orders (minimize market impact)
* ✅ Reduce slippage
* ✅ DCA (Dollar Cost Averaging)

Benefits:

* 📉 Reduced market impact
* 💰 Better average price
* 🎯 Predictable execution

Example Scenario:
Goal: Buy 1 BTC without moving the market
TWAP Setup: 10 intervals over 300 seconds (5 minutes)

Execution:
00:00 → Buy 0.1 BTC @ \$50,000
00:30 → Buy 0.1 BTC @ \$50,050
01:00 → Buy 0.1 BTC @ \$50,020
01:30 → Buy 0.1 BTC @ \$49,980
02:00 → Buy 0.1 BTC @ \$50,010
...continues...

Result: Average price = \$50,015 (better than market buy)

TWAP Timeline:
Order Size: 1.0 BTC
Intervals: 10
Duration: 300s

│
│ 0.1 BTC  0.1 BTC  0.1 BTC  0.1 BTC  0.1 BTC
│    ↓        ↓        ↓        ↓        ↓
├────┼────────┼────────┼────────┼────────┼────►Time
0s  30s     60s     90s     120s    150s   ...300s

Each interval: 30 seconds apart
Each order: 0.1 BTC (1.0 ÷ 10)

6️⃣ Grid Trading Strategy
Definition: Places multiple buy and sell orders at preset intervals within a price range.
When to Use:

* ✅ Sideways/ranging markets
* ✅ Automated trading
* ✅ Capitalize on volatility

Strategy:

* Places buy orders below current price
* Places sell orders above current price
* Profits from price oscillations

Example Scenario:
Range: \$48,000 - \$52,000
Grids: 10 levels
Quantity: 0.01 BTC per level

Grid Setup:
\$52,000: SELL 0.01 BTC
\$51,556: SELL 0.01 BTC
\$51,111: SELL 0.01 BTC
\$50,667: SELL 0.01 BTC
\$50,222: SELL 0.01 BTC
━━━━━━━━━━━━━━━━━━━━━━━
\$50,000: Current Price 🔵
━━━━━━━━━━━━━━━━━━━━━━━
\$49,778: BUY 0.01 BTC
\$49,333: BUY 0.01 BTC
\$48,889: BUY 0.01 BTC
\$48,444: BUY 0.01 BTC
\$48,000: BUY 0.01 BTC

Profit Mechanism:
- Buy at \$49,333 → Sell at \$49,778 = \$4.45 profit
- Buy at \$48,889 → Sell at \$49,333 = \$4.44 profit
- Repeats automatically

Grid Performance:
Initial Setup: \$10,000 capital
Grid Range: $48k-$52k (10 levels)

Price Movement Pattern:
   $52k ┐
        │   ╱╲      ╱╲
        │  ╱  ╲    ╱  ╲
   $50k ┤ ╱    ╲  ╱    ╲
        │╱      ╲╱      ╲
   $48k ┘
        └──────────────────► Time

Each complete cycle (up & down):
- Buys on the way down
- Sells on the way up
- Profit per cycle: ~\$40-50 (0.4-0.5%)


📁 Project Structure
binance-futures-bot/
│
├── 📂 src/                          # Source code directory
│   ├── 📄 __init__.py               # Package initializer
│   ├── 📄 config.py                 # Configuration management
│   │   ├── API credentials loading
│   │   ├── Environment settings
│   │   └── Default parameters
│   │
│   ├── 📄 client.py                 # Binance API client wrapper
│   │   ├── API connection handling
│   │   ├── Request/response processing
│   │   ├── Rate limiting management
│   │   └── Error handling
│   │
│   ├── 📄 validators.py             # Input validation utilities
│   │   ├── Symbol validation
│   │   ├── Price validation
│   │   ├── Quantity validation
│   │   └── Side validation
│   │
│   ├── 📄 logger.py                 # Logging configuration
│   │   ├── File logging
│   │   ├── Console logging
│   │   ├── Structured log format
│   │   └── Log levels management
│   │
│   ├── 📄 market_orders.py          # Market order implementation
│   │   ├── Market order execution
│   │   ├── Price checking
│   │   └── CLI interface
│   │
│   ├── 📄 limit_orders.py           # Limit order implementation
│   │   ├── Limit order execution
│   │   ├── Time-in-force handling
│   │   └── CLI interface
│   │
│   ├── 📄 main.py                   # Main application entry point
│   │   ├── Application initialization
│   │   ├── Configuration validation
│   │   └── CLI launcher
│   │
│   ├── 📂 advanced/                 # Advanced order types
│   │   ├── 📄 __init__.py           # Package initializer
│   │   ├── 📄 stop_limit.py         # Stop-limit orders
│   │   │   ├── Stop price trigger
│   │   │   ├── Limit price execution
│   │   │   └── CLI interface
│   │   │
│   │   ├── 📄 oco.py                # OCO orders
│   │   │   ├── Take-profit order
│   │   │   ├── Stop-loss order
│   │   │   └── Order monitoring
│   │   │
│   │   ├── 📄 twap.py               # TWAP strategy
│   │   │   ├── Order splitting logic
│   │   │   ├── Time-based execution
│   │   │   ├── Progress tracking
│   │   │   └── Average price calculation
│   │   │
│   │   └── 📄 grid.py               # Grid trading strategy
│   │       ├── Grid level calculation
│   │       ├── Buy/sell order placement
│   │       ├── Position management
│   │       └── Profit tracking
│   │
│   └── 📂 ui/                       # User interface
│       ├── 📄 __init__.py           # Package initializer
│       └── 📄 cli_interface.py      # Enhanced CLI
│           ├── Interactive menu
│           ├── Color-coded output
│           ├── Tabulated displays
│           ├── Account dashboard
│           └── Order management
│
├── 📂 tests/                        # Test suite
│   ├── 📄 __init__.py               # Test package initializer
│   └── 📄 test_orders.py            # Unit tests
│       ├── Validator tests
│       ├── Order placement tests
│       └── Integration tests
│
├── 📂 logs/                         # Log files directory
│   └── 📄 bot.log                   # Application logs
│       ├── Timestamped entries
│       ├── Order details
│       ├── Error traces
│       └── API responses
│
├── 📄 .env.example                  # Environment template
├── 📄 .gitignore                    # Git ignore rules
├── 📄 requirements.txt              # Python dependencies
├── 📄 README.md                     # This file
└── 📄 report.pdf                    # Project report

Module Dependencies
main.py
  │
  ├─► config.py ──► .env
  ├─► logger.py ──► logs/bot.log
  └─► ui/cli_interface.py
       │
       ├─► market_orders.py
       │    ├─► client.py ──► Binance API
       │    ├─► validators.py
       │    └─► logger.py
       │
       ├─► limit_orders.py
       │    ├─► client.py
       │    ├─► validators.py
       │    └─► logger.py
       │
       └─► advanced/
            ├─► stop_limit.py
            ├─► oco.py
            ├─► twap.py
            └─► grid.py
                 │
                 ├─► client.py
                 ├─► validators.py
                 └─► logger.py


🖼️ Examples & Screenshots
Example 1: Interactive CLI Session
══════════════════════════════════════════════════════════════════
    BINANCE FUTURES TRADING BOT
    Advanced Order Management System
══════════════════════════════════════════════════════════════════

MAIN MENU
╒════════╤═════════════════════╤═══════════════════════════════════╕
│ Option │ Order Type          │ Description                       │
╞════════╪═════════════════════╪═══════════════════════════════════╡
│ 1      │ Market Order        │ Execute at current market price   │
│ 2      │ Limit Order         │ Execute at specified price        │
│ 3      │ Stop-Limit Order    │ Trigger limit order at stop price │
│ 4      │ OCO Order           │ One-Cancels-the-Other (TP + SL)   │
│ 5      │ TWAP Order          │ Time-Weighted Average Price       │
│ 6      │ Grid Strategy       │ Automated grid trading            │
│ 7      │ View Account        │ Check balance and positions       │
│ 8      │ View Open Orders    │ List all open orders              │
│ 9      │ Cancel Order        │ Cancel a specific order           │
│ 0      │ Exit                │ Exit the application              │
╘════════╧═════════════════════╧═══════════════════════════════════╛

Select an option: 1

=== MARKET ORDER ===
Enter symbol (e.g., BTCUSDT): BTCUSDT
Enter side (BUY/SELL): BUY
Enter quantity: 0.01

Confirm Market Order:
  Symbol: BTCUSDT
  Side: BUY
  Quantity: 0.01

Proceed? (y/n): y

============================================================
BINANCE FUTURES - MARKET ORDER
============================================================
💰 Current price: \$50,234.56
📤 Placing MARKET order: BUY 0.01 BTCUSDT...
✅ Market order placed successfully!
   Order ID: 123456789
   Status: FILLED
   Side: BUY
   Quantity: 0.01

Press Enter to continue...

Example 2: Account Dashboard
Select an option: 7

=== ACCOUNT INFORMATION ===

╒═════════╤═════════════════╤═════════════════╤═════════════════╕
│ Asset   │ Wallet Balance  │ Available       │ Unrealized PnL  │
╞═════════╪═════════════════╪═════════════════╪═════════════════╡
│ USDT    │ \$10,000.00      │ \$8,500.00       │ \$0.00           │
╘═════════╧═════════════════╧═════════════════╧═════════════════╛

Open Positions:
╒═══════════╤══════════╤═══════════════╤═════════════════╤══════════╕
│ Symbol    │ Amount   │ Entry Price   │ Unrealized PnL  │ Leverage │
╞═══════════╪══════════╪═══════════════╪═════════════════╪══════════╡
│ BTCUSDT   │ 0.03     │ \$50,000.00    │ \$7.05           │ 1        │
│ ETHUSDT   │ 0.50     │ \$3,000.00     │ \$5.00           │ 1        │
╘═══════════╧══════════╧═══════════════╧═════════════════╧══════════╛

Press Enter to continue...

Example 3: TWAP Execution
Select an option: 5

=== TWAP ORDER ===
Enter symbol (e.g., BTCUSDT): BTCUSDT
Enter side (BUY/SELL): BUY
Enter total quantity: 0.1
Enter number of intervals: 10
Enter duration (seconds): 300

Confirm TWAP Order:
  Symbol: BTCUSDT
  Side: BUY
  Total Quantity: 0.1
  Intervals: 10
  Duration: 300s (5.0 minutes)
  Quantity per interval: 0.010000

Proceed? (y/n): y

============================================================
BINANCE FUTURES - TWAP ORDER
============================================================

📊 TWAP Strategy Details:
   Total Quantity: 0.1
   Intervals: 10
   Duration: 300s (5.0 minutes)
   Quantity per interval: 0.010000
   Time between orders: 30.0s

💰 Starting price: \$50,234.56

📤 [1/10] Placing order at 14:30:00...
✅ Order filled at \$50,234.56

⏳ Waiting 30.0s for next order...

📤 [2/10] Placing order at 14:30:30...
✅ Order filled at \$50,245.23

⏳ Waiting 30.0s for next order...

📤 [3/10] Placing order at 14:31:00...
✅ Order filled at \$50,221.89

... continues ...

════════════════════════════════════════════════════════════
TWAP EXECUTION SUMMARY
════════════════════════════════════════════════════════════
Total orders placed: 10/10
Total quantity executed: 0.100000/0.1
Average execution price: \$50,238.45
Final market price: \$50,250.12

Press Enter to continue...

Example 4: Grid Strategy Setup
Select an option: 6

=== GRID TRADING STRATEGY ===
Enter symbol (e.g., BTCUSDT): BTCUSDT
Enter lower price bound: 48000
Enter upper price bound: 52000
Enter number of grid levels: 10
Enter quantity per grid: 0.01

Confirm Grid Strategy:
  Symbol: BTCUSDT
  Price Range: \$48,000.00 - \$52,000.00
  Grid Levels: 10
  Quantity per Level: 0.01

============================================================
BINANCE FUTURES - GRID TRADING STRATEGY
============================================================

💰 Current price: \$50,234.56

📊 Grid Strategy Details:
   Symbol: BTCUSDT
   Range: \$48,000.00 - \$52,000.00
   Number of grids: 10
   Price step: \$444.44
   Quantity per grid: 0.01

📐 Grid Levels:
   Level 1: \$48,000.00
   Level 2: \$48,444.44
   Level 3: \$48,888.89
   Level 4: \$49,333.33
   Level 5: \$49,777.78 🔵 CURRENT
   Level 6: \$50,222.22
   Level 7: \$50,666.67
   Level 8: \$51,111.11
   Level 9: \$51,555.56
   Level 10: \$52,000.00

⚠️ Total capital required: ~\$500.00
   This will place 10 buy orders below current price
   and 10 sell orders above current price

Proceed with grid setup? (y/n): y

📤 Placing grid orders...
   [1/10] BUY limit @ \$48,000.00... ✅ Order ID: 111111111
   [2/10] BUY limit @ \$48,444.44... ✅ Order ID: 111111112
   [3/10] BUY limit @ \$48,888.89... ✅ Order ID: 111111113
   [4/10] BUY limit @ \$49,333.33... ✅ Order ID: 111111114
   [5/10] BUY limit @ \$49,777.78... ✅ Order ID: 111111115
   [6/10] SELL limit @ \$50,222.22... ✅ Order ID: 222222221
   [7/10] SELL limit @ \$50,666.67... ✅ Order ID: 222222222
   [8/10] SELL limit @ \$51,111.11... ✅ Order ID: 222222223
   [9/10] SELL limit @ \$51,555.56... ✅ Order ID: 222222224
   [10/10] SELL limit @ \$52,000.00... ✅ Order ID: 222222225

════════════════════════════════════════════════════════════
GRID STRATEGY SUMMARY
════════════════════════════════════════════════════════════
✅ Buy orders placed: 5
✅ Sell orders placed: 5
Total orders: 10/10

📋 Buy Orders (below current price):
   ID 111111111: BUY 0.01 @ \$48,000.00
   ID 111111112: BUY 0.01 @ \$48,444.44
   ID 111111113: BUY 0.01 @ \$48,888.89
   ID 111111114: BUY 0.01 @ \$49,333.33
   ID 111111115: BUY 0.01 @ \$49,777.78

📋 Sell Orders (above current price):
   ID 222222221: SELL 0.01 @ \$50,222.22
   ID 222222222: SELL 0.01 @ \$50,666.67
   ID 222222223: SELL 0.01 @ \$51,111.11
   ID 222222224: SELL 0.01 @ \$51,555.56
   ID 222222225: SELL 0.01 @ \$52,000.00

💡 Tip: Monitor your orders and adjust the grid as market conditions change

Press Enter to continue...

Example 5: Log File Output
logs/bot.log:
2025-10-29 14:30:00 - BinanceBot - INFO - ============================================================
2025-10-29 14:30:00 - BinanceBot - INFO - Binance Futures Trading Bot Started
2025-10-29 14:30:00 - BinanceBot - INFO - Testnet Mode: True
2025-10-29 14:30:00 - BinanceBot - INFO - ============================================================
2025-10-29 14:30:05 - BinanceBot - INFO - Initialized Binance client (Testnet: True)
2025-10-29 14:30:10 - BinanceBot - INFO - Current price for BTCUSDT: 50234.56
2025-10-29 14:30:12 - BinanceBot - INFO - ORDER_PLACED: MARKET - BUY 0.01 BTCUSDT
2025-10-29 14:30:13 - BinanceBot - INFO - ORDER_FILLED: 123456789 - BUY 0.01 BTCUSDT at 50234.56
2025-10-29 14:35:20 - BinanceBot - INFO - ORDER_PLACED: LIMIT - SELL 0.01 BTCUSDT at 52000
2025-10-29 14:40:15 - BinanceBot - INFO - Grid strategy deployed for BTCUSDT: 5 buys, 5 sells
2025-10-29 14:45:00 - BinanceBot - INFO - TWAP completed for BTCUSDT: 10/10 orders executed
2025-10-29 14:50:00 - BinanceBot - ERROR - ORDER_FAILED: MARKET - BTCUSDT - Error: Insufficient balance
2025-10-29 15:00:00 - BinanceBot - INFO - Application closed by user


🧪 Testing
Running Unit Tests
bashDownloadCopy code# Run all tests
pytest tests/

# Run with verbose output
pytest tests/ -v

# Run specific test file
pytest tests/test_orders.py

# Run with coverage report
pytest tests/ --cov=src --cov-report=html

# Run specific test function
pytest tests/test_orders.py::TestValidators::test_validate_symbol_valid
Test Coverage Report
bashDownloadCopy code# Generate HTML coverage report
pytest tests/ --cov=src --cov-report=html

# Open report in browser
# The report will be in htmlcov/index.html
Manual Testing Checklist
Before deploying to production:

*  ✅ Test all order types on testnet
*  ✅ Verify API credentials work correctly
*  ✅ Check logging output is detailed
*  ✅ Test error handling (wrong symbols, insufficient balance)
*  ✅ Validate input validation catches bad inputs
*  ✅ Test with different symbols (BTC, ETH, etc.)
*  ✅ Verify order cancellation works
*  ✅ Test TWAP with different intervals
*  ✅ Test Grid strategy in ranging market
*  ✅ Check account balance updates correctly

Test Scenarios
Scenario 1: Market Order Test
bashDownloadCopy code# Test market buy
python src/market_orders.py BTCUSDT BUY 0.001

# Test market sell
python src/market_orders.py BTCUSDT SELL 0.001

# Expected: Both orders execute immediately
Scenario 2: Limit Order Test
bashDownloadCopy code# Test limit buy (below market)
python src/limit_orders.py BTCUSDT BUY 0.001 45000

# Test limit sell (above market)
python src/limit_orders.py BTCUSDT SELL 0.001 55000

# Expected: Orders placed but not filled immediately
Scenario 3: Error Handling Test
bashDownloadCopy code# Test invalid symbol
python src/market_orders.py INVALIDBTC BUY 0.01
# Expected: Validation error

# Test invalid quantity
python src/market_orders.py BTCUSDT BUY -0.01
# Expected: Validation error

# Test invalid side
python src/market_orders.py BTCUSDT HOLD 0.01
# Expected: Validation error

🔧 Troubleshooting
Common Issues and Solutions
1️⃣ API Connection Errors
Problem:
Error: Invalid API key or secret

Solutions:

* ✅ Verify API credentials in .env file
* ✅ Ensure no extra spaces in API key/secret
* ✅ Check if API key is enabled for Futures
* ✅ Verify IP whitelist (if enabled)
* ✅ Regenerate API keys if necessary

Debug Steps:
bashDownloadCopy code# Check .env file exists
ls -la .env

# Verify credentials are loaded
python -c "from src.config import Config; print(Config.API_KEY[:10])"
2️⃣ Insufficient Balance
Problem:
Error: Insufficient balance

Solutions:

* ✅ Check account balance
* ✅ Transfer funds to Futures wallet
* ✅ Reduce order quantity
* ✅ For testnet: Request test funds

Check Balance:
bashDownloadCopy code# Run interactive CLI
python src/main.py
# Select option 7 (View Account)
3️⃣ Module Import Errors
Problem:
ModuleNotFoundError: No module named 'binance'

Solutions:
bashDownloadCopy code# Ensure virtual environment is activated
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt

# Verify installation
pip list | grep binance
4️⃣ Rate Limiting
Problem:
Error: Too many requests

Solutions:

* ⏳ Wait a few minutes before retrying
* 📉 Reduce order frequency
* ⚙️ Increase delays in TWAP/Grid strategies
* 📊 Monitor API usage

Rate Limits:

* Market Data: 2400 requests/minute
* Order Placement: 1200 requests/minute
* Account Info: 300 requests/minute

5️⃣ Order Not Filling
Problem:
Limit order placed but not executing

Solutions:

* 💰 Check if price has reached limit price
* 📊 Market may have moved away from limit price
* 🔍 View open orders to check status
* ⏰ Wait for price to return to limit price

Check Order Status:
bashDownloadCopy code# Interactive CLI → Option 8 (View Open Orders)
python src/main.py
6️⃣ Testnet vs Mainnet Confusion
Problem:
Can't see my real funds

Solutions:

* ✅ Check BINANCE_TESTNET setting in .env
* ✅ Testnet uses fake funds (not real money)
* ✅ Set BINANCE_TESTNET=False for production

Current Mode:
bashDownloadCopy codepython -c "from src.config import Config; print(f'Testnet: {Config.TESTNET}')"
7️⃣ Permission Errors (Linux/Mac)
Problem:
Permission denied: 'logs/bot.log'

Solutions:
bashDownloadCopy code# Create logs directory
mkdir -p logs

# Set permissions
chmod 755 logs

# Run again
python src/main.py
8️⃣ Symbol Validation Errors
Problem:
Error: Only USDT-M futures are supported

Solutions:

* ✅ Use USDT pairs only (BTCUSDT, ETHUSDT, etc.)
* ✅ Symbol must be uppercase
* ✅ Check symbol exists on Binance Futures

Valid Symbols:

* ✅ BTCUSDT
* ✅ ETHUSDT
* ✅ BNBUSDT
* ❌ BTCBUSD (not USDT-M)
* ❌ btcusdt (lowercase)

9️⃣ Grid Strategy Not Placing All Orders
Problem:
Grid placed 5/10 orders

Solutions:

* 💰 Check available balance
* 📊 Reduce grid range or levels
* 🔍 Check logs for specific errors
* ⏰ API rate limiting may be active

🔟 TWAP Execution Interrupted
Problem:
TWAP completed 5/10 intervals

Solutions:

* 🌐 Check internet connection
* 💰 Verify sufficient balance throughout execution
* 📊 Check market hours (may be maintenance)
* 🔄 Script can be restarted to continue

Debugging Tips
Enable Debug Logging
.env:
envDownloadCopy codeLOG_LEVEL=DEBUG
Check Log Files
bashDownloadCopy code# View recent logs
tail -f logs/bot.log

# Search for errors
grep ERROR logs/bot.log

# View last 50 lines
tail -n 50 logs/bot.log
Test API Connection
pythonDownloadCopy code# test_connection.py
from src.client import client

try:
    price = client.get_current_price('BTCUSDT')
    print(f"✅ Connection successful! BTC Price: ${price:,.2f}")
except Exception as e:
    print(f"❌ Connection failed: {e}")
bashDownloadCopy codepython test_connection.py


Development Setup
bashDownloadCopy code# Clone your fork
git clone https://github.com/yourusername/binance-futures-bot.git

# Create branch
git checkout -b feature/new-feature

# Install development dependencies
pip install -r requirements.txt
pip install pytest-cov black flake8

# Make changes and test
pytest tests/

# Format code
black src/

# Check style
flake8 src/

# Commit and push
git add .
git commit -m "Add new feature"
git push origin feature/new-feature




📝 Changelog
Version 1.0.0 (2025-10-29)
Initial Release
Core Features:

* ✅ Market Orders
* ✅ Limit Orders

Advanced Features:

* ✅ Stop-Limit Orders
* ✅ OCO Orders (Take Profit + Stop Loss)
* ✅ TWAP Strategy
* ✅ Grid Trading Strategy

Infrastructure:

* ✅ Enhanced CLI Interface
* ✅ Comprehensive Logging
* ✅ Input Validation
* ✅ Unit Tests
* ✅ Documentation


Made with ❤️ by Traders, for Traders
⭐ Star this repo if you find it useful!
Report Bug • Request Feature