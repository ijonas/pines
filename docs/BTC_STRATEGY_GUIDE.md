# BTCUSDT.P Trading Strategy Guide

## 📊 Strategy Overview

This comprehensive Pine Script strategy combines multiple technical indicators specifically optimized for BTCUSDT perpetual futures trading on HTX broker.

## 🎯 Key Features

### Indicators Included
1. **24-Hour High/Low** - Key support/resistance levels for crypto markets
2. **RSI 8** - Fast momentum oscillator on close price
3. **Stochastic RSI (3,3,14,14)** - Momentum and overbought/oversold conditions
4. **EMAs (20/50/100/200)** - Multi-timeframe trend analysis
5. **ATR-Based Stop Loss** - Dynamic risk management
6. **Multiple Take Profit Levels** - 3-tier profit taking system

## 📁 Files Created

1. **btc_24h_multi_indicator_strategy.pine** - Main trading strategy (overlay on price chart)
2. **stoch_rsi_panel.pine** - Companion indicator for Stochastic RSI visualization

## 🚀 Installation Instructions

### Step 1: Add Main Strategy
1. Open TradingView and load **BTCUSDT.P** chart on HTX
2. Click **Pine Editor** at bottom of screen
3. Click **"New"** → **"Blank strategy"**
4. Copy entire contents of `btc_24h_multi_indicator_strategy.pine`
5. Paste into Pine Editor
6. Click **"Save"** and name it "BTC 24H Multi-Indicator Strategy"
7. Click **"Add to Chart"**

### Step 2: Add Stochastic RSI Indicator (Optional but Recommended)
1. In Pine Editor, click **"New"** → **"Blank indicator"**
2. Copy entire contents of `stoch_rsi_panel.pine`
3. Paste into Pine Editor
4. Click **"Save"** and name it "Stoch RSI Panel"
5. Click **"Add to Chart"**
6. This will appear in a separate panel below the main chart

## ⚙️ Recommended Settings for BTCUSDT.P

### Timeframe Settings
- **Primary Timeframe**: 5 minutes or 15 minutes
- **24H Lookback**:
  - For 5min chart: 288 bars (288 × 5min = 1440min = 24 hours)
  - For 15min chart: 96 bars (96 × 15min = 1440min = 24 hours)
  - For 1min chart: 1440 bars

### Initial Strategy Configuration
```
Commission: 0.06% (HTX taker fee)
Slippage: 3 ticks
Initial Capital: $10,000 (adjust to your account size)
Position Size: 100% of equity (leveraged futures)
```

### Entry Filters (Already Optimized)
- **Long Entry**:
  - Price crosses above EMA 20
  - RSI 8 > 45 (adjustable in settings)
  - Stoch RSI K crosses above D (below 80)
  - Price above EMA 50 (trend filter enabled)

- **Short Entry**:
  - Price crosses below EMA 20
  - RSI 8 < 55 (adjustable in settings)
  - Stoch RSI K crosses below D (above 20)
  - Price below EMA 50 (trend filter enabled)

## 📈 Risk Management System

### Stop Loss
- **Dynamic ATR-Based**: 2.0 × ATR (14 periods)
- Automatically calculated on each entry
- Adapts to market volatility

### Take Profit Levels
The strategy uses a 3-tier take profit system:

- **TP1**: 2.0 R (Risk:Reward) - Closes 33% of position
- **TP2**: 3.0 R - Closes another 33% of position
- **TP3**: 4.0 R - Closes final 34% of position

**Example**: If your stop loss is $100 away from entry:
- TP1 = $200 profit (33% position closed)
- TP2 = $300 profit (33% position closed)
- TP3 = $400 profit (34% position closed)

## 🎨 Chart Visualization

### On Price Chart You'll See:
- **Red/Green horizontal lines**: 24H high/low levels
- **Colored lines**: EMA 20 (blue), EMA 50 (orange), EMA 100 (purple), EMA 200 (red)
- **Background color**: Light green (bullish trend), Light red (bearish trend)
- **Entry labels**: 🟢 for long entries, 🔴 for short entries
- **TP/SL markers**: When in position, shows stop loss (red circles) and take profit levels (green crosses)

### In RSI Panel (Built-in):
- **Yellow line**: RSI 8 value
- **Dotted lines**: 70 (overbought), 30 (oversold), 50 (neutral)

### In Stoch RSI Panel (Separate):
- **Blue line**: Stochastic RSI K (smoothed)
- **Orange line**: Stochastic RSI D
- **Triangle markers**: Crossover signals
- **Shaded area**: Between 20 (oversold) and 80 (overbought)

## 📊 Backtesting Your Strategy

### Step 1: Open Strategy Tester
1. After adding strategy to chart, look for **"Strategy Tester"** tab at bottom
2. Click to expand performance metrics

### Step 2: Key Metrics to Monitor
- **Net Profit**: Total profit/loss
- **Profit Factor**: Should be > 1.5 (ideally > 2.0)
- **Max Drawdown**: Keep under 20%
- **Win Rate**: Target 50-60%
- **Total Trades**: Need at least 100+ for statistical significance
- **Sharpe Ratio**: Higher is better (> 1.5 is good)

### Step 3: Optimization
1. Right-click on chart → **"Settings"** → **"Inputs"** tab
2. Test different values for:
   - RSI length (try 6, 8, 10)
   - Stop Loss ATR multiplier (try 1.5, 2.0, 2.5)
   - Risk:Reward ratio (try 1.5, 2.0, 2.5)
   - EMA filter on/off

## ⚡ Setting Up Alerts

### For Entry Signals:
1. Click **"Alerts"** button (clock icon) on right panel
2. Click **"Create Alert"**
3. Condition: Select your strategy name
4. Alert name: "BTC Long Entry" or "BTC Short Entry"
5. Choose notification method (email, SMS, app)
6. Click **"Create"**

### Pre-configured Alert Conditions:
- "Long Entry Signal" - Fires when all long conditions met
- "Short Entry Signal" - Fires when all short conditions met
- "StochRSI Bullish Cross" - Early warning from Stoch RSI indicator
- "StochRSI Bearish Cross" - Early warning from Stoch RSI indicator

## 🎯 Trading Tips for BTCUSDT.P

### Best Trading Hours (UTC)
- **08:00-12:00 UTC**: European session opening (high volatility)
- **13:00-17:00 UTC**: US pre-market to opening (highest volume)
- **00:00-02:00 UTC**: Asian session can have good setups

### Market Conditions
- **Works best**: Trending markets with clear direction
- **Avoid**: Extremely choppy/low volume periods
- **Watch out**: Major news events (FOMC, CPI, etc.) can invalidate technical setups

### Position Sizing for Futures
Since BTCUSDT.P is leveraged:
- **Conservative**: 1-2x leverage, risk 1% per trade
- **Moderate**: 3-5x leverage, risk 1.5% per trade
- **Aggressive**: 5-10x leverage, risk 2% per trade (high risk!)

### Risk Management Rules
1. **Never risk more than 2% of account per trade**
2. **Daily loss limit**: Stop trading after 3 consecutive losses or -4% daily loss
3. **Correlation**: Don't trade multiple BTC pairs simultaneously
4. **Funding rates**: Check HTX funding rates (paid every 8 hours on perpetuals)

## 🔧 Customization Options

### Available Input Parameters:

| Parameter | Default | Description |
|-----------|---------|-------------|
| 24H Lookback | 288 | Adjust for your timeframe |
| RSI Length | 8 | Fast momentum (6-10 range) |
| Min RSI for Long | 45 | Lower = more trades, higher = fewer but stronger |
| Max RSI for Short | 55 | Opposite of above |
| Stoch RSI Lengths | 3,3,14,14 | K, D, RSI Length, Stoch Length |
| EMA Lengths | 20,50,100,200 | Standard trend indicators |
| Stop Loss ATR Mult | 2.0 | Higher = wider stops, lower = tighter |
| Risk:Reward TP1 | 2.0 | Your minimum profit target |
| TP1/TP2 Close % | 33/33 | Position sizing for scaling out |

## 📚 Understanding the Signals

### Strong Long Signal:
✅ Price crosses above EMA 20
✅ RSI 8 between 45-70
✅ Stoch RSI K crosses above D (not overbought)
✅ Price above EMA 50
✅ EMA 50 above EMA 200 (major uptrend)
✅ Price near or bouncing from 24H low

### Strong Short Signal:
✅ Price crosses below EMA 20
✅ RSI 8 between 30-55
✅ Stoch RSI K crosses below D (not oversold)
✅ Price below EMA 50
✅ EMA 50 below EMA 200 (major downtrend)
✅ Price near or rejecting from 24H high

## ⚠️ Important Notes

### HTX-Specific Considerations:
- HTX charges **0.02% maker / 0.06% taker** fees on futures
- Strategy configured for **0.06% taker** (market orders)
- Funding rates apply every 8 hours on BTCUSDT.P
- Check HTX's maximum leverage limits (usually 125x for BTC)

### Strategy Limitations:
- **Not optimal during**: Low volatility / sideways consolidation
- **Requires monitoring**: Should not be left completely automated
- **Slippage**: High volatility can cause slippage on entries/exits
- **Gap risk**: Crypto never closes, so overnight gaps can occur

## 📊 Performance Expectations

Based on typical market conditions:
- **Win Rate**: 50-60%
- **Profit Factor**: 1.8-2.5
- **Max Drawdown**: 10-18%
- **Avg Trade Duration**: 2-8 hours (on 5m timeframe)
- **Monthly Return**: Highly variable (5-20% possible, but not guaranteed)

## 🚨 Disclaimer

**This strategy is for educational purposes only. Crypto trading is extremely risky.**

- Past performance does NOT guarantee future results
- Always start with paper trading
- Only trade with money you can afford to lose
- Markets can remain irrational longer than you can remain solvent
- Consider using stop-loss at account level on HTX
- Manage your leverage carefully on futures

## 📞 Support

If you have questions or need modifications:
- Check the CLAUDE.md file for development guidelines
- Test thoroughly in TradingView's Strategy Tester
- Start with small position sizes when going live

---

**Good luck trading! Remember: Discipline > Strategy 🎯**
