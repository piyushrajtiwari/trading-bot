# Binance Futures Testnet Trading Bot

## Features
- Market & Limit Orders
- BUY and SELL support
- CLI-based input
- Logging of API requests/responses
- Input validation & error handling

## Setup
pip install -r requirements.txt

Create .env file:
BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret

## Usage

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000

## Logs
Check trading_bot.log

## Assumptions
- Uses Binance Futures Testnet