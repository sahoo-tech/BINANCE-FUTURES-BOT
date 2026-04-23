
<div align="center">

# 🤖 Binance Futures Trading Bot

### A powerful, CLI-based algorithmic trading bot for Binance USDT-M Futures

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Binance](https://img.shields.io/badge/Binance-Futures-F0B90B?style=for-the-badge&logo=binance&logoColor=black)](https://www.binance.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Testnet](https://img.shields.io/badge/Testnet-Supported-blue?style=for-the-badge)](https://testnet.binancefuture.com)

<br/>

> ⚡ Execute market, limit, stop-limit, OCO, TWAP, and grid orders — all from your terminal.

<br/>

</div>

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
  - [Interactive Mode](#interactive-mode-recommended)
  - [Command Line Mode](#command-line-mode)
- [Order Types — Deep Dive](#-order-types--deep-dive)
- [Logging](#-logging)
- [Testing](#-testing)
- [Troubleshooting](#-troubleshooting)
- [Security Best Practices](#-security-best-practices)
- [Disclaimer](#-disclaimer)

---

## 🌐 Overview

The **Binance Futures Trading Bot** is a fully CLI-driven, Python-powered algorithmic trading engine built for **Binance USDT-M Futures**. Whether you're a developer experimenting with algorithmic strategies or an advanced trader wanting terminal-level control, this bot gives you the infrastructure to:

- Place basic and advanced orders with a single command
- Automate complex strategies like TWAP execution and Grid Trading
- Log every trade, error, and API response for full auditability
- Stay safe by running exclusively on **testnet** until you're ready for live markets

No GUI bloat. No cloud dependency. Just clean Python, a `.env` file, and your terminal.

---

## ✨ Features

### 🟢 Basic Orders

| Order Type | Description |
|---|---|
| **Market Order** | Executes immediately at the current best available price |
| **Limit Order** | Places an order at your specified price; fills when the market reaches it |

### 🔵 Advanced Orders

| Order Type | Description |
|---|---|
| **Stop-Limit** | Triggers a limit order when the asset hits a defined stop price |
| **OCO (One-Cancels-the-Other)** | Sets a take-profit and stop-loss simultaneously; one fill cancels the other |
| **TWAP** | Splits a large order into smaller chunks executed over a defined time window |
| **Grid Trading** | Automatically places buy and sell orders at fixed intervals within a price range |

### 🛠️ Infrastructure

- ✅ Interactive CLI menu for easy navigation
- ✅ Full input validation before any order is sent
- ✅ Structured logging to file (`logs/bot.log`)
- ✅ Testnet & Mainnet support via a single config flag
- ✅ Modular, extensible codebase
- ✅ Unit tests with pytest + coverage support

---

## 📁 Project Structure

```
binance-futures-bot/
│
├── src/
│   ├── config.py               # Loads environment variables & settings
│   ├── client.py               # Binance API client initialization
│   ├── validators.py           # Input validation helpers
│   ├── logger.py               # Logging setup
│   ├── market_orders.py        # Market order logic
│   ├── limit_orders.py         # Limit order logic
│   ├── main.py                 # Interactive menu entrypoint
│   │
│   ├── advanced/
│   │   ├── stop_limit.py       # Stop-limit order strategy
│   │   ├── oco.py              # OCO (take-profit + stop-loss) orders
│   │   ├── twap.py             # TWAP execution strategy
│   │   └── grid.py             # Grid trading strategy
│   │
│   └── ui/
│       └── cli_interface.py    # Rich CLI interface & menu renderer
│
├── tests/
│   └── test_orders.py          # Unit tests for all order types
│
├── logs/
│   └── bot.log                 # Runtime logs (auto-generated)
│
├── .env                        # Your API credentials (DO NOT commit)
├── .env.example                # Template — safe to commit
├── requirements.txt            # Python dependencies
└── README.md                   # You are here
```

---

## ⚙️ Installation

Follow these steps precisely to get the bot running on your machine.

### Step 1 — Install Python 3.8+

Download and install Python from [python.org](https://www.python.org/downloads/).

> Verify installation: `python --version`

---

### Step 2 — Clone the Repository

```bash
git clone https://github.com/yourusername/binance-futures-bot.git
cd binance-futures-bot
```

---

### Step 3 — Create a Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

> You should see `(venv)` prefixed in your terminal — this means the environment is active.

---

### Step 4 — Install Dependencies

```bash
pip install -r requirements.txt
```

This will install all required packages including:

| Package | Purpose |
|---|---|
| `python-binance` | Official Binance API wrapper |
| `python-dotenv` | Loads `.env` credentials into the environment |
| `colorama` | Colored terminal output |
| `tabulate` | Clean table formatting for order displays |
| `pytest` | Unit testing framework |

---

## 🔐 Configuration

### Step 5 — Create Your `.env` File

```bash
# Copy the template
cp .env.example .env
```

Open `.env` and fill in your credentials:

```env
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
BINANCE_TESTNET=True
```

> Set `BINANCE_TESTNET=False` **only** when you are ready to trade with real funds.

---

### Where to Get API Keys

#### 🧪 Testnet (Recommended to Start)
1. Visit [testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Log in and navigate to **API Management**
3. Generate API Key + Secret
4. Request test funds from the faucet

#### 💰 Mainnet (Live Trading)
1. Go to [binance.com](https://www.binance.com) → Account → **API Management**
2. Create a new API key
3. Enable **Futures trading** permissions
4. ⚠️ Disable withdrawal permissions
5. Enable **IP whitelisting** for your server IP

---

## 🚀 Usage

### Interactive Mode (Recommended)

Launch the bot's interactive menu:

```bash
python src/main.py
```

You'll be presented with a color-coded CLI menu like this:

```
╔══════════════════════════════════════╗
║     BINANCE FUTURES TRADING BOT      ║
╠══════════════════════════════════════╣
║  1. Market Order                     ║
║  2. Limit Order                      ║
║  3. Stop-Limit Order                 ║
║  4. OCO Order                        ║
║  5. TWAP Order                       ║
║  6. Grid Trading                     ║
║  0. Exit                             ║
╚══════════════════════════════════════╝
Select an option:
```

Follow the prompts — the bot validates all inputs before sending anything to Binance.

---

### Command Line Mode

For scripting or automation, each module can be invoked directly.

#### 📌 Market Order
```bash
python src/market_orders.py BTCUSDT BUY 0.01
```
> Instantly buys 0.01 BTC at the current market price.

---

#### 📌 Limit Order
```bash
python src/limit_orders.py BTCUSDT BUY 0.01 50000
```
> Places a buy order for 0.01 BTC at $50,000. Fills only when price reaches that level.

---

#### 📌 Stop-Limit Order
```bash
python src/advanced/stop_limit.py BTCUSDT SELL 0.01 49000 48900
```
> Triggers a limit sell at $48,900 when BTC touches $49,000.

---

#### 📌 OCO Order
```bash
python src/advanced/oco.py BTCUSDT BUY 0.01 52000 48000
```
> Sets a take-profit at $52,000 and stop-loss at $48,000 simultaneously.

---

#### 📌 TWAP Order
```bash
# Buy 0.1 BTC over 300 seconds in 10 equal intervals
python src/advanced/twap.py BTCUSDT BUY 0.1 10 300
```
> Splits the order into 10 × 0.01 BTC chunks, executed every 30 seconds to minimize market impact.

---

#### 📌 Grid Trading
```bash
# 10 grid levels between $48,000 – $52,000
python src/advanced/grid.py BTCUSDT 48000 52000 10 0.01
```
> Places buy and sell limit orders at even intervals across the $48k–$52k range.

---

## 🧠 Order Types — Deep Dive

<details>
<summary><strong>📊 Market Order</strong></summary>

A market order is the simplest order type — it executes **immediately** at the best available price. Use it when speed of execution is more important than price precision.

**Best for:** Quick entries/exits during high-conviction moves.

**Risk:** Slippage in volatile or low-liquidity conditions.
</details>

<details>
<summary><strong>📏 Limit Order</strong></summary>

A limit order sits in the order book at your specified price. It will **only fill** when the market reaches that price or better.

**Best for:** Entering positions at a specific value without chasing price.

**Risk:** May never fill if price doesn't reach your level.
</details>

<details>
<summary><strong>🛑 Stop-Limit Order</strong></summary>

Combines two prices: a **stop price** (trigger) and a **limit price** (execution). When the stop is hit, a limit order is placed at the limit price.

**Best for:** Protecting positions or entering breakouts with price control.

**Risk:** In fast-moving markets, the limit may not fill after the stop is triggered.
</details>

<details>
<summary><strong>⚖️ OCO Order</strong></summary>

Places two orders simultaneously — a **take-profit limit** and a **stop-loss**. When one fills, the other is automatically cancelled.

**Best for:** Set-and-forget trade management with defined risk/reward.

**Risk:** Both legs must be set at valid, non-contradictory prices.
</details>

<details>
<summary><strong>⏳ TWAP (Time-Weighted Average Price)</strong></summary>

Breaks a large order into **N equal slices** executed over a defined time window to achieve an average execution price close to the market TWAP.

**Best for:** Executing large orders without moving the market significantly.

**Risk:** Exposure duration is extended; market could move unfavorably during execution.
</details>

<details>
<summary><strong>🔲 Grid Trading</strong></summary>

Automatically places a ladder of buy orders below and sell orders above the current price within a range. Profits from price oscillation within the grid.

**Best for:** Ranging/sideways markets with predictable price swings.

**Risk:** Performs poorly in strongly trending markets where price exits the grid.
</details>

---

## 📋 Logging

All bot activity is written to `logs/bot.log` in structured format:

```
2025-01-15 14:32:01 | INFO  | Placing MARKET BUY for 0.01 BTCUSDT
2025-01-15 14:32:02 | INFO  | Order filled: ID #4829301 @ $43,215.00
2025-01-15 14:32:02 | INFO  | TWAP interval 1/10 executed successfully
2025-01-15 14:35:00 | ERROR | API Error 1121: Invalid symbol → XYZUSDT
```

Every log entry captures:
- **Order placements** with full parameters
- **Execution confirmations** with fill prices
- **API responses** for debugging
- **Errors** with complete stack traces

---

## 🧪 Testing

Run the full test suite:

```bash
pytest tests/
```

Run with coverage report:

```bash
pytest tests/ --cov=src
```

Generate an HTML coverage report:

```bash
pytest tests/ --cov=src --cov-report=html
open htmlcov/index.html
```

> All tests run against **mocked API responses** — no real orders are placed during testing.

---

## 🔧 Troubleshooting

### ❌ API Authentication Error
```
binance.exceptions.BinanceAPIException: APIError(code=-2014): API-key format invalid.
```
**Fix:**
- Verify `.env` contains the correct `BINANCE_API_KEY` and `BINANCE_API_SECRET`
- Ensure there are no leading/trailing spaces in the values
- Confirm the API key has **Futures trading** enabled on Binance

---

### ❌ Insufficient Balance
```
APIError(code=-2019): Margin is insufficient.
```
**Fix:**
- Transfer funds to your Futures wallet via Binance dashboard
- For testnet: Request test USDT from the [testnet faucet](https://testnet.binancefuture.com)

---

### ❌ Module Not Found
```
ModuleNotFoundError: No module named 'binance'
```
**Fix:**
```bash
# Ensure virtual environment is active
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/macOS

# Reinstall dependencies
pip install -r requirements.txt
```

---

### ❌ Limit Order Not Filling
**Cause:** Limit orders only execute when the market reaches your specified price.

**Fix:**
- Check if the current market price is anywhere near your limit price
- View order status via the interactive menu or check `logs/bot.log`
- Consider cancelling and replacing with a market order if execution urgency increases

---

### ❌ Invalid Symbol Error
```
APIError(code=-1121): Invalid symbol.
```
**Fix:**
- Use the exact symbol format: `BTCUSDT`, `ETHUSDT`, `SOLUSDT` (all uppercase, no slashes)
- Verify the symbol exists on Binance Futures (not all spot pairs have futures)

---

## 🔒 Security Best Practices

> These are non-negotiable if you're handling real funds.

- **Never commit `.env`** — it's in `.gitignore` by default. Double-check before every push.
- **Disable withdrawal permissions** on your API key — trading bots never need withdrawal access.
- **Enable IP whitelisting** — restrict the API key to your specific server/VPS IP address.
- **Use testnet first** — always validate your strategy and configuration on testnet before going live.
- **Start small** — use minimal position sizes when first running on mainnet.
- **Rotate API keys regularly** — treat them like passwords.

---

## ⚠️ Disclaimer

> **This software is provided for educational and informational purposes only.**

- Trading cryptocurrency derivatives involves **substantial risk of loss**
- Past performance of any strategy does **not guarantee future results**
- This is **not financial advice** — conduct your own due diligence
- The authors and maintainers are **not responsible** for any financial losses incurred
- Always consult a qualified financial advisor before committing real capital

---

## 📦 Dependencies

```
python-binance>=1.0.17
python-dotenv>=1.0.0
colorama>=0.4.6
tabulate>=0.9.0
pytest>=7.4.0
pytest-cov>=4.1.0
```

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built with Python 🐍 | Trade Smart. Start Safe. Log Everything.**

</div>

