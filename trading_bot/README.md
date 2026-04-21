# Binance Futures Testnet Trading Bot

## 📌 Overview

A Python CLI-based trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

## ⚙️ Setup Instructions

1. Clone repository

2. Install dependencies:
   pip install -r requirements.txt

3. Create `.env` file:
   API_KEY=your_key
   API_SECRET=your_secret

4. Run the bot

## ▶️ Usage

### MARKET Order

python cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.01

### LIMIT Order

python cli.py --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.01 --price 60000

## 📁 Project Structure

* client.py → Binance connection
* orders.py → Order logic
* validators.py → Input validation
* cli.py → CLI entry point

## 🧾 Logging

Logs are stored in `logs/app.log` including:

* API requests
* responses
* errors

## ⚠️ Assumptions

* Using Binance Futures Testnet
* Only supports MARKET & LIMIT orders

## ✅ Features

* CLI input validation
* Structured code
* Logging & error handling
* Supports BUY & SELL
