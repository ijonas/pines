#!/usr/bin/env python3
"""
TradingView to Telegram Webhook Server
=======================================
Receives webhook alerts from TradingView and forwards them to Telegram bot.

Author: Pine Script Collection
Version: 1.0
"""

import os
import json
import logging
from datetime import datetime
from flask import Flask, request, jsonify
from dotenv import load_dotenv
import requests

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('webhook.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Configuration
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')
WEBHOOK_SECRET = os.getenv('WEBHOOK_SECRET', '')  # Optional security

# Validate configuration
if not TELEGRAM_BOT_TOKEN:
    logger.warning("⚠️ TELEGRAM_BOT_TOKEN not found in environment variables!")
    logger.warning("⚠️ Set it in Railway Variables tab")
else:
    logger.info(f"✅ TELEGRAM_BOT_TOKEN configured")

if not TELEGRAM_CHAT_ID:
    logger.warning("⚠️ TELEGRAM_CHAT_ID not found in environment variables!")
    logger.warning("⚠️ Set it in Railway Variables tab")
else:
    logger.info(f"✅ TELEGRAM_CHAT_ID configured: {TELEGRAM_CHAT_ID}")

logger.info(f"✅ Webhook server initialized")
logger.info(f"📱 Telegram bot: @trades_top_bot")
logger.info(f"🌍 Environment: {os.getenv('RAILWAY_ENVIRONMENT', 'local')}")


def send_telegram_message(message):
    """
    Send a message to Telegram using the bot API.

    Args:
        message (str): The message to send

    Returns:
        bool: True if successful, False otherwise
    """
    # Check if credentials are configured
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        logger.error("❌ Telegram credentials not configured!")
        logger.error("Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID in Railway Variables")
        return False

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"

    payload = {
        'chat_id': TELEGRAM_CHAT_ID,
        'text': message,
        'parse_mode': 'HTML',  # Enable HTML formatting
        'disable_web_page_preview': True
    }

    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()

        logger.info(f"✅ Message sent to Telegram successfully")
        return True

    except requests.exceptions.RequestException as e:
        logger.error(f"❌ Failed to send Telegram message: {e}")
        return False


def format_trade_message(data):
    """
    Format the trading signal into a nice Telegram message.

    Args:
        data (dict or str): TradingView alert data

    Returns:
        str: Formatted HTML message for Telegram
    """
    # If data is a string, send it as-is
    if isinstance(data, str):
        return f"📊 <b>TradingView Alert</b>\n\n{data}"

    # Parse JSON data
    strategy = data.get('strategy', 'Unknown Strategy')
    action = data.get('action', 'SIGNAL')
    symbol = data.get('symbol', data.get('ticker', 'N/A'))
    price = data.get('price', data.get('close', 'N/A'))
    time = data.get('time', data.get('timenow', datetime.now().strftime('%Y-%m-%d %H:%M:%S')))

    # Additional optional fields
    stop_loss = data.get('stop_loss', data.get('sl'))
    take_profit = data.get('take_profit', data.get('tp'))
    timeframe = data.get('timeframe', data.get('interval'))

    # Choose emoji based on action
    emoji = "🟢" if action.upper() in ['BUY', 'LONG'] else "🔴" if action.upper() in ['SELL', 'SHORT'] else "🟡"

    # Build message
    message = f"{emoji} <b>TRADE SIGNAL</b>\n\n"
    message += f"<b>Strategy:</b> {strategy}\n"
    message += f"<b>Action:</b> {action.upper()}\n"
    message += f"<b>Symbol:</b> {symbol}\n"
    message += f"<b>Price:</b> {price}\n"

    if timeframe:
        message += f"<b>Timeframe:</b> {timeframe}\n"

    if stop_loss:
        message += f"<b>Stop Loss:</b> {stop_loss}\n"

    if take_profit:
        message += f"<b>Take Profit:</b> {take_profit}\n"

    message += f"\n🕒 {time}\n"
    message += f"\n📊 <i>TradingView Alert</i>"

    return message


@app.route('/')
def home():
    """Health check endpoint."""
    return jsonify({
        'status': 'running',
        'service': 'TradingView → Telegram Webhook',
        'bot': '@trades_top_bot',
        'version': '1.0'
    })


@app.route('/health')
def health():
    """Detailed health check."""
    return jsonify({
        'status': 'healthy',
        'telegram_bot_configured': bool(TELEGRAM_BOT_TOKEN),
        'telegram_chat_configured': bool(TELEGRAM_CHAT_ID),
        'webhook_secret_enabled': bool(WEBHOOK_SECRET),
        'environment': os.getenv('RAILWAY_ENVIRONMENT', 'local'),
        'timestamp': datetime.now().isoformat(),
        'bot_token_length': len(TELEGRAM_BOT_TOKEN) if TELEGRAM_BOT_TOKEN else 0,
        'chat_id': TELEGRAM_CHAT_ID if TELEGRAM_CHAT_ID else 'NOT_SET'
    })


@app.route('/webhook', methods=['POST'])
def webhook():
    """
    Main webhook endpoint for TradingView alerts.

    Expected JSON format:
    {
        "strategy": "Strategy Name",
        "action": "BUY/SELL",
        "symbol": "BTCUSDT",
        "price": "63450.25",
        "time": "2025-10-05 14:23:15",
        "stop_loss": "62000" (optional),
        "take_profit": "65000" (optional),
        "timeframe": "5m" (optional)
    }

    Or plain text message.
    """
    try:
        # Log incoming request
        logger.info("=" * 50)
        logger.info(f"📨 Received webhook from {request.remote_addr}")

        # Optional: Validate webhook secret
        if WEBHOOK_SECRET:
            auth_header = request.headers.get('Authorization', '')
            provided_secret = request.headers.get('X-Webhook-Secret', '')

            if not (auth_header == f"Bearer {WEBHOOK_SECRET}" or provided_secret == WEBHOOK_SECRET):
                logger.warning(f"⚠️ Unauthorized webhook attempt from {request.remote_addr}")
                return jsonify({'error': 'Unauthorized'}), 401

        # Get content type
        content_type = request.content_type or 'application/json'

        # Parse request data
        if 'application/json' in content_type:
            data = request.get_json()
            if not data:
                logger.error("❌ Empty JSON payload")
                return jsonify({'error': 'Empty payload'}), 400

            logger.info(f"📦 Received JSON: {json.dumps(data, indent=2)}")
            message = format_trade_message(data)

        else:
            # Plain text
            data = request.data.decode('utf-8')
            if not data:
                logger.error("❌ Empty payload")
                return jsonify({'error': 'Empty payload'}), 400

            logger.info(f"📦 Received text: {data}")
            message = format_trade_message(data)

        # Send to Telegram
        success = send_telegram_message(message)

        if success:
            logger.info("=" * 50)
            return jsonify({
                'status': 'success',
                'message': 'Alert sent to Telegram',
                'timestamp': datetime.now().isoformat()
            }), 200
        else:
            logger.error("=" * 50)
            return jsonify({
                'status': 'error',
                'message': 'Failed to send to Telegram'
            }), 500

    except json.JSONDecodeError as e:
        logger.error(f"❌ JSON decode error: {e}")
        logger.error("=" * 50)
        return jsonify({'error': 'Invalid JSON format'}), 400

    except Exception as e:
        logger.error(f"❌ Unexpected error: {e}")
        logger.error("=" * 50)
        return jsonify({'error': str(e)}), 500


@app.route('/test', methods=['GET', 'POST'])
def test():
    """
    Test endpoint to verify Telegram integration.
    Access via browser: http://localhost:5000/test
    """
    test_message = """
🧪 <b>TEST MESSAGE</b>

This is a test message from your TradingView webhook server.

<b>Strategy:</b> Test Strategy
<b>Action:</b> TEST
<b>Symbol:</b> BTCUSDT
<b>Price:</b> $63,450.25

🕒 """ + datetime.now().strftime('%Y-%m-%d %H:%M:%S') + """

✅ If you received this, your webhook is working!
    """

    success = send_telegram_message(test_message)

    if success:
        return jsonify({
            'status': 'success',
            'message': 'Test message sent! Check your Telegram.'
        }), 200
    else:
        return jsonify({
            'status': 'error',
            'message': 'Failed to send test message. Check logs.'
        }), 500


if __name__ == '__main__':
    # Development server
    # In production, use gunicorn: gunicorn -w 4 -b 0.0.0.0:5000 app:app

    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'False').lower() == 'true'

    logger.info("=" * 50)
    logger.info("🚀 Starting TradingView Webhook Server")
    logger.info(f"📍 Port: {port}")
    logger.info(f"🔧 Debug mode: {debug}")
    logger.info("=" * 50)
    logger.info("📝 Endpoints:")
    logger.info("   GET  /           - Health check")
    logger.info("   GET  /health     - Detailed health status")
    logger.info("   POST /webhook    - TradingView webhook (main)")
    logger.info("   GET  /test       - Send test message to Telegram")
    logger.info("=" * 50)

    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )
