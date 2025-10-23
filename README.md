# Binance Futures Order Bot

A CLI-based trading bot for Binance USDT-M Futures that supports multiple order types with robust logging, validation, and documentation.

## Features

### Core Orders (Mandatory)
- Market Orders
- Limit Orders

### Advanced Orders (Bonus)
- Stop-Limit Orders
- OCO (One-Cancels-the-Other) Orders
- TWAP (Time-Weighted Average Price) Strategy
- Grid Trading Strategy

## Prerequisites

1. Python 3.7 or higher
2. Binance account with API keys
3. Required Python packages (see [requirements.txt](requirements.txt))

## Installation

1. Clone or download this repository
2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root with your Binance API credentials:
   ```env
   BINANCE_API_KEY=your_api_key_here
   BINANCE_API_SECRET=your_api_secret_here
   ```

## Usage

You can use the bot in two ways:

### 1. Interactive UI (Recommended for beginners)

Simply run the bot without any arguments to launch the interactive text-based UI:

```bash
py -m src.bot_controller
```

The UI will guide you through placing different types of orders with clear prompts and validation.

### 2. Command Line Interface

#### Using the Main Controller

```bash
py -m src.bot_controller [order_type] [arguments]
```

##### Market Order
```bash
py -m src.bot_controller market BTCUSDT BUY 0.01
```

##### Limit Order
```bash
py -m src.bot_controller limit BTCUSDT BUY 0.01 50000
```

##### Stop-Limit Order
```bash
py -m src.bot_controller stop_limit BTCUSDT BUY 0.01 49000 50000
```

##### OCO Order
```bash
py -m src.bot_controller oco BTCUSDT BUY 0.01 49000 48900 51000
```

##### TWAP Order
```bash
py -m src.bot_controller twap BTCUSDT BUY 0.1 10 30
```

##### Grid Orders
```bash
py -m src.bot_controller grid BTCUSDT 52000 48000 5 0.01
```

##### Launch UI explicitly
```bash
py -m src.bot_controller ui
```

### 3. Using Individual Modules

#### Market Orders
```bash
py -m src.market_orders BTCUSDT BUY 0.01
```

#### Limit Orders
```bash
py -m src.limit_orders BTCUSDT BUY 0.01 50000
```

#### Stop-Limit Orders
```bash
py -m src.advanced.stop_limit BTCUSDT BUY 0.01 49000 50000
```

#### OCO Orders
```bash
py -m src.advanced.oco BTCUSDT BUY 0.01 49000 48900 51000
```

#### TWAP Orders
```bash
py -m src.advanced.twap BTCUSDT BUY 0.1 10 30
```

#### Grid Orders
```bash
py -m src.advanced.grid BTCUSDT 52000 48000 5 0.01
```

## File Structure

```
[project_root]/
│
├── /src/                    # All source code
│   ├── binance_client.py    # Shared Binance client with logging
│   ├── market_orders.py     # Market order logic
│   ├── limit_orders.py      # Limit order logic
│   ├── bot_controller.py    # Main controller for all order types
│   ├── ui.py                # Interactive text-based UI
│   ├── /advanced/           # Folder for advanced orders
│   │   ├── stop_limit.py    # Stop-limit order logic
│   │   ├── oco.py           # OCO order logic
│   │   ├── twap.py          # TWAP strategy
│   │   └── grid.py          # Grid trading strategy
│
├── bot.log                  # Logs (API calls, errors, executions)
├── requirements.txt         # Python dependencies
├── report.pdf               # Analysis (screenshots, explanations)
└── README.md                # Setup, dependencies, usage
```

## Logging

All actions, errors, and executions are logged in `bot.log` with timestamps. The log format is:

```
[timestamp] - [level] - [action]: [details]
```

## Security

- Never share your API keys
- The `.env` file is excluded from version control for security
- Use read-only API keys for testing

## Disclaimer

This bot is for educational purposes only. Trading cryptocurrencies involves significant risk. Always test with small amounts first and never invest more than you can afford to lose.