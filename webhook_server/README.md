# 📡 TradingView to Telegram Webhook Server

Send TradingView alerts directly to your Telegram bot **@trades_top_bot** using this Flask webhook server.

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Telegram account
- TradingView account (Free or Pro)
- ngrok account (free) for development

### 1. Installation

```bash
# Navigate to webhook_server directory
cd webhook_server

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Mac/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Get Your Telegram Bot Token

You already have the bot **@trades_top_bot**. You need the API token:

1. Open Telegram and search for **@BotFather**
2. Send `/mybots`
3. Select your bot **@trades_top_bot**
4. Click **"API Token"** to reveal it
5. Copy the token (format: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

### 3. Get Your Telegram Chat ID

**Method 1: Using a Bot**
1. Start a chat with **@userinfobot** or **@get_id_bot**
2. Send any message
3. The bot will reply with your Chat ID
4. Copy the number (e.g., `123456789`)

**Method 2: Using API**
1. Send a message to your bot **@trades_top_bot**
2. Visit: `https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates`
3. Look for `"chat":{"id":123456789}`
4. Copy the ID number

**For Group Chats:**
1. Add your bot to the group
2. Send a message in the group
3. Use Method 2 above
4. Group IDs start with `-` (e.g., `-1001234567890`)

### 4. Configure Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your credentials
nano .env  # or use any text editor
```

Edit `.env`:
```env
TELEGRAM_BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz
TELEGRAM_CHAT_ID=123456789
PORT=5000
DEBUG=False
```

**Optional Security:**
```env
WEBHOOK_SECRET=your_random_secret_here
```

Generate a random secret:
```bash
openssl rand -hex 32
```

### 5. Test the Server Locally

```bash
# Start the Flask server
python app.py
```

You should see:
```
🚀 Starting TradingView Webhook Server
📍 Port: 5000
🔧 Debug mode: False
...
```

**Test the connection:**

Open your browser: `http://localhost:5000/test`

This will send a test message to your Telegram. If successful, you'll see:
```json
{
  "status": "success",
  "message": "Test message sent! Check your Telegram."
}
```

Check your Telegram for the test message! ✅

---

## 🌐 Setting Up ngrok (Development)

ngrok creates a public URL that tunnels to your localhost, allowing TradingView to send webhooks.

### 1. Install ngrok

**Mac (Homebrew):**
```bash
brew install ngrok
```

**Linux:**
```bash
curl -s https://ngrok-agent.s3.amazonaws.com/ngrok.asc | sudo tee /etc/apt/trusted.gpg.d/ngrok.asc >/dev/null
echo "deb https://ngrok-agent.s3.amazonaws.com buster main" | sudo tee /etc/apt/sources.list.d/ngrok.list
sudo apt update && sudo apt install ngrok
```

**Windows:**
Download from https://ngrok.com/download

### 2. Sign Up & Authenticate

1. Create free account: https://dashboard.ngrok.com/signup
2. Get your authtoken from dashboard
3. Authenticate:
```bash
ngrok config add-authtoken YOUR_AUTH_TOKEN
```

### 3. Start ngrok Tunnel

```bash
# In a NEW terminal (keep your Flask server running in another)
ngrok http 5000
```

You'll see:
```
Forwarding  https://abc123.ngrok.io -> http://localhost:5000
```

**Copy the HTTPS URL** (e.g., `https://abc123.ngrok.io`) - you'll need it for TradingView.

⚠️ **Important**: ngrok free tier generates a new URL every time you restart. For production, use a static domain or deploy to a server.

---

## 📊 Configure TradingView Alerts

### Step 1: Create an Alert

1. Open your TradingView chart with your Pine Script strategy
2. Click the **"Alert"** button (clock icon) or press `Alt + A`
3. Set **Condition** to your strategy (e.g., "Momentum Scalper Pro: Long" or "Short")

### Step 2: Configure Webhook

**Alert Name:**
```
{{strategy.order.action}} - {{ticker}} @ {{close}}
```

**Webhook URL:**
```
https://your-ngrok-url.ngrok.io/webhook
```

Example: `https://abc123.ngrok.io/webhook`

### Step 3: Message Format

Choose **JSON** or **Plain Text** format:

#### Option A: JSON Format (Recommended)

```json
{
  "strategy": "{{strategy.order.comment}}",
  "action": "{{strategy.order.action}}",
  "symbol": "{{ticker}}",
  "price": "{{close}}",
  "time": "{{timenow}}",
  "timeframe": "{{interval}}",
  "exchange": "{{exchange}}"
}
```

#### Option B: Enhanced JSON (with SL/TP)

```json
{
  "strategy": "Momentum Scalper Pro",
  "action": "{{strategy.order.action}}",
  "symbol": "{{ticker}}",
  "price": "{{close}}",
  "stop_loss": "{{strategy.order.stop}}",
  "take_profit": "{{strategy.order.limit}}",
  "time": "{{timenow}}",
  "timeframe": "{{interval}}"
}
```

#### Option C: Plain Text Format

```
🔔 {{strategy.order.action}} SIGNAL

Symbol: {{ticker}}
Price: {{close}}
Time: {{timenow}}
Timeframe: {{interval}}

Strategy: {{strategy.order.comment}}
```

### Step 4: Optional - Add Webhook Secret

If you set `WEBHOOK_SECRET` in your `.env`:

1. Click **"Webhook URL"** in TradingView alert
2. The webhook secret cannot be added in TradingView UI directly
3. **Workaround**: Use a query parameter:
   ```
   https://your-ngrok-url.ngrok.io/webhook?secret=your_secret_here
   ```
   (Then modify app.py to check `request.args.get('secret')`)

**OR** skip the secret for simplicity (fine for development).

### Step 5: Save & Test

1. Click **"Create"**
2. Trigger the alert condition manually or wait for a signal
3. Check your Telegram for the message! 📱

---

## 📱 Example Telegram Messages

### Simple Alert
```
🟢 TRADE SIGNAL

Strategy: Momentum Scalper Pro
Action: BUY
Symbol: BTCUSDT
Price: 63450.25

🕒 2025-10-05 14:23:15

📊 TradingView Alert
```

### With Stop Loss & Take Profit
```
🔴 TRADE SIGNAL

Strategy: VWAP Reversal
Action: SELL
Symbol: ETHUSDT
Price: 2845.67
Timeframe: 15m
Stop Loss: 2900.00
Take Profit: 2750.00

🕒 2025-10-05 14:23:15

📊 TradingView Alert
```

---

## 🔧 Advanced Configuration

### Running with Gunicorn (Production)

```bash
# Install gunicorn (already in requirements.txt)
pip install gunicorn

# Run with 4 worker processes
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# With logging
gunicorn -w 4 -b 0.0.0.0:5000 app:app --access-logfile access.log --error-logfile error.log
```

### Deploying to Production

For production, you need a server with a static IP or domain. Options:

1. **DigitalOcean/Linode/AWS** - VPS server
2. **Heroku** - Easy deployment (free tier available)
3. **Railway.app** - Modern PaaS
4. **Render** - Free tier with static URLs

Example Heroku deployment:
```bash
# Install Heroku CLI, then:
heroku create your-tradingview-webhook
git push heroku main
heroku config:set TELEGRAM_BOT_TOKEN=your_token
heroku config:set TELEGRAM_CHAT_ID=your_chat_id
```

### Custom Message Formatting

Edit the `format_trade_message()` function in `app.py`:

```python
def format_trade_message(data):
    # Your custom formatting here
    emoji = "🚀" if action == "BUY" else "💥"

    message = f"{emoji} <b>{action}</b>\n\n"
    message += f"💰 Price: ${price}\n"
    # ... add your custom fields
    return message
```

---

## 🐛 Troubleshooting

### Server not starting

**Error: `TELEGRAM_BOT_TOKEN not found`**
- Check your `.env` file exists
- Verify the token is correct (no spaces)
- Make sure you activated the virtual environment

**Error: `Address already in use`**
```bash
# Find process using port 5000
lsof -i :5000

# Kill it
kill -9 <PID>

# Or use a different port in .env
PORT=5001
```

### ngrok Issues

**Error: `authentication failed`**
```bash
ngrok config add-authtoken YOUR_AUTH_TOKEN
```

**URL changes every restart**
- Use ngrok paid plan for static domain
- Or deploy to production server

### TradingView not sending webhooks

1. **Check ngrok is running** - The URL must be active
2. **Verify HTTPS** - TradingView requires HTTPS (ngrok provides this)
3. **Check alert settings** - Webhook URL must be exact
4. **Test manually**:
```bash
curl -X POST https://your-ngrok-url.ngrok.io/webhook \
  -H "Content-Type: application/json" \
  -d '{"strategy":"Test","action":"BUY","symbol":"BTCUSDT","price":"63000"}'
```

### Telegram messages not sending

**Check bot token:**
```bash
# Test API directly
curl https://api.telegram.org/bot<YOUR_TOKEN>/getMe
```

**Check chat ID:**
- Make sure you sent `/start` to your bot first
- For groups, make sure bot is an admin
- Verify Chat ID is correct (no spaces)

**Test endpoint:**
```bash
# Visit in browser
http://localhost:5000/test
```

### Check Logs

```bash
# View real-time logs
tail -f webhook.log

# View Flask console logs
# (Shows in terminal where you ran python app.py)
```

---

## 📝 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check - returns server status |
| `/health` | GET | Detailed health information |
| `/webhook` | POST | Main endpoint for TradingView alerts |
| `/test` | GET/POST | Send test message to Telegram |

### Example Test with curl

**Test webhook with JSON:**
```bash
curl -X POST http://localhost:5000/webhook \
  -H "Content-Type: application/json" \
  -d '{
    "strategy": "Test Strategy",
    "action": "BUY",
    "symbol": "BTCUSDT",
    "price": "63450.25",
    "time": "2025-10-05 14:23:15"
  }'
```

**Test webhook with plain text:**
```bash
curl -X POST http://localhost:5000/webhook \
  -H "Content-Type: text/plain" \
  -d "BUY BTCUSDT at 63450.25"
```

---

## 🔒 Security Best Practices

1. **Never commit `.env` file** - It's in `.gitignore`
2. **Use WEBHOOK_SECRET** in production
3. **Use HTTPS** always (ngrok provides this)
4. **Validate incoming data** (already implemented)
5. **Rate limiting** - Consider adding for production:
```python
from flask_limiter import Limiter
limiter = Limiter(app, default_limits=["100 per minute"])
```

6. **Monitor logs** - Check for suspicious activity
7. **Update dependencies** regularly:
```bash
pip install --upgrade -r requirements.txt
```

---

## 📚 Useful Resources

- [TradingView Webhook Documentation](https://www.tradingview.com/support/solutions/43000529348-i-want-to-know-more-about-webhooks/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [ngrok Documentation](https://ngrok.com/docs)
- [Flask Documentation](https://flask.palletsprojects.com/)

---

## 🆘 Support

If you encounter issues:

1. Check the logs: `webhook.log`
2. Test with `/test` endpoint
3. Verify `.env` configuration
4. Check ngrok is running
5. Test with curl (see examples above)

---

## 📋 Checklist for Going Live

- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created with valid credentials
- [ ] Flask server starts successfully
- [ ] `/test` endpoint sends message to Telegram
- [ ] ngrok installed and authenticated
- [ ] ngrok tunnel running (`ngrok http 5000`)
- [ ] TradingView alert configured with ngrok URL
- [ ] Test alert triggers successfully
- [ ] Message appears in Telegram
- [ ] For production: Deploy to VPS/Heroku/Railway

---

**Happy Trading! 📊💰**

*Remember: Test thoroughly with paper trading before using real money.*
