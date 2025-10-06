# 📚 Complete Usage Guide - Pine Script Trading Library

## Table of Contents

1. [Quick Start](#quick-start)
2. [Strategies](#strategies)
3. [Indicators](#indicators)
4. [Strategy Combinations](#strategy-combinations)
5. [Optimization Guide](#optimization-guide)
6. [Troubleshooting](#troubleshooting)

---

## Quick Start

### Installation (All Scripts)

1. Go to [TradingView](https://www.tradingview.com)
2. Open the **Pine Editor** (bottom of screen)
3. Click **"New"** → **"Blank strategy"** (for strategies) or **"Blank indicator"** (for indicators)
4. Copy the entire script from the file
5. Paste into Pine Editor
6. Click **"Save"** and name your script
7. Click **"Add to Chart"**

### First-Time Setup Checklist

- [ ] Account on TradingView (Free or Pro)
- [ ] Choose your instrument (stock, forex, crypto, futures)
- [ ] Select appropriate timeframe (see each strategy's recommendations)
- [ ] Enable extended hours data if trading market open strategies
- [ ] Configure alerts if desired

---

## Strategies

## 1. Momentum Scalper Pro

### 📋 Strategy Overview
**File**: `strategies/momentum_scalper_pro.pine`
**Type**: Scalping / Day Trading
**Best Timeframes**: 5m (optimal), 3m, 15m
**Win Rate Target**: ~65%

### 🎯 When to Use
- High liquidity markets during active trading hours
- Trending markets with clear momentum
- When volatility is elevated (check ATR)

### ⚙️ Setup Instructions

1. **Add to Chart**
   - Instrument: High liquidity stocks or major forex pairs
   - Timeframe: 5 minutes
   - Add script to chart

2. **Key Settings to Adjust**
   ```
   RSI Length: 14 (default) - Lower (8-10) for faster signals
   Pivot Lookback: 5 (default) - Higher (7-10) for more reliable divergences
   Volume Surge Multiplier: 1.5 (default) - Higher (2.0) for more selective entries
   Stop Loss ATR Multiplier: 1.5 (default) - Adjust based on volatility
   Risk:Reward Ratio: 2.0 (default) - Higher (2.5-3.0) for better profitability
   ```

3. **Visual Indicators**
   - **Green/Red background**: Trend direction (above/below 50 EMA)
   - **"Bull Div" / "Bear Div" labels**: Divergence detected
   - **Green/Red entry labels**: Entry signals with prices

### 📊 Interpretation

**Bullish Divergence Signal**:
- Price makes lower low
- RSI makes higher low
- Volume > 1.5x average
- Price above 50 EMA (if filter enabled)
- **Action**: BUY signal generated

**Bearish Divergence Signal**:
- Price makes higher high
- RSI makes lower high
- Volume > 1.5x average
- Price below 50 EMA (if filter enabled)
- **Action**: SELL signal generated

### 🎚️ Optimization Tips

| Parameter | Conservative | Aggressive | Notes |
|-----------|-------------|------------|-------|
| Pivot Lookback | 10 | 3 | Lower = more signals, less reliable |
| Volume Multiplier | 2.0 | 1.2 | Lower = more trades |
| Stop Loss ATR | 2.0 | 1.0 | Lower = tighter stops, more risk |
| R:R Ratio | 3.0 | 1.5 | Higher = fewer wins but bigger |

### ⚠️ Common Mistakes
- ❌ Trading during low volume hours (lunch time, after hours)
- ❌ Ignoring trend filter in strong trends
- ❌ Using on low liquidity instruments
- ❌ Not adjusting ATR multiplier for different instruments

---

## 2. VWAP Reversal Strategy

### 📋 Strategy Overview
**File**: `strategies/vwap_reversal.pine`
**Type**: Mean Reversion / Intraday
**Best Timeframes**: 5m, 15m, 1h
**Market Type**: Range-bound, choppy markets

### 🎯 When to Use
- Index futures (ES, NQ) during regular sessions
- Large-cap stocks in consolidation
- When ADX < 25 (weak trend)
- Price oscillating around VWAP

### ⚙️ Setup Instructions

1. **Add to Chart**
   - Instrument: Index futures or large-cap stocks
   - Timeframe: 5m or 15m
   - Add script to chart

2. **Key Settings to Adjust**
   ```
   VWAP Anchor: "Session" (default) - "Week" for swing trades
   Entry at Std Dev Band: 2 (default) - Use 2nd or 3rd band
   Stop Loss ATR Multiplier: 2.0 (default)
   Take Profit Target: "VWAP" (default) or "Opposite Band"
   Enable Partial TP: true - Take 50% at VWAP, rest at opposite band
   ```

3. **Visual Indicators**
   - **Blue line**: VWAP
   - **Green/Red bands**: Standard deviation levels (1σ, 2σ, 3σ)
   - **Shaded area**: Between +1σ and -1σ
   - **Entry labels**: Show entry price and band touched

### 📊 Interpretation

**Long Entry**:
- Price touches lower band (e.g., -2σ)
- Volume > 1.2x average (if filter enabled)
- RSI < 30 (if filter enabled)
- **Target**: VWAP (mean reversion)

**Short Entry**:
- Price touches upper band (e.g., +2σ)
- Volume > 1.2x average (if filter enabled)
- RSI > 70 (if filter enabled)
- **Target**: VWAP (mean reversion)

### 🎚️ Optimization Tips

| Timeframe | Entry Band | VWAP Anchor | Stop ATR | Notes |
|-----------|-----------|-------------|----------|-------|
| 5m | 2nd band | Session | 2.0 | Intraday scalping |
| 15m | 2nd/3rd band | Session | 2.5 | Day trading |
| 1h | 3rd band | Week | 3.0 | Swing entries |

### 📈 Performance Tips
- **Best in ranging markets**: Check if ADX < 25
- **Avoid strong trends**: If price stays above/below VWAP all day, skip
- **Session reset**: Use "Session" anchor for intraday, "Week" for swing
- **Combine with Volume Profile**: Enter at high volume nodes near bands

### ⚠️ Common Mistakes
- ❌ Trading VWAP reversals in strong trending markets
- ❌ Entering at 1st band (too close to VWAP, low R:R)
- ❌ Not waiting for volume confirmation
- ❌ Using wrong VWAP anchor for your timeframe

---

## 3. Breakout Hunter

### 📋 Strategy Overview
**File**: `strategies/breakout_hunter.pine`
**Type**: Momentum / Breakout
**Best Timeframes**: 5m, 15m, 1h
**Market Type**: Consolidation → Breakout

### 🎯 When to Use
- Cryptocurrencies during consolidation phases
- Momentum stocks before earnings or news
- After multi-hour/day consolidation patterns
- When volatility is compressing (narrow ranges)

### ⚙️ Setup Instructions

1. **Add to Chart**
   - Instrument: Crypto or momentum stocks
   - Timeframe: 15m (optimal for crypto)
   - Add script to chart

2. **Key Settings to Adjust**
   ```
   Consolidation Lookback: 20 (default)
   Range Compression %: 0.02 (2%) - Lower for tighter consolidations
   Min Consolidation Bars: 10 (default) - Higher (15-20) for more reliable
   Breakout Volume Multiplier: 2.0 (default) - Higher (2.5-3.0) for quality
   Use HTF Filter: true - Enables 15m/1h trend confirmation
   HTF Timeframe: "15" or "60"
   False Breakout Filter: true - Requires 3 bars confirmation
   ```

3. **Visual Indicators**
   - **Yellow box**: Current consolidation zone
   - **Yellow background**: Inside consolidation
   - **Orange dashed line**: Breakout level
   - **Purple line**: Higher timeframe EMA
   - **Volume bars**: Orange = breakout volume

### 📊 Interpretation

**Bullish Breakout**:
1. Yellow consolidation box appears (range < 2% of price)
2. Price breaks above consolidation high
3. Volume > 2x average
4. Price above HTF EMA (if filter enabled)
5. ADX > 20 (if filter enabled)
6. After 3 bars above breakout level (if false breakout filter on)
7. **Action**: LONG entry

**Bearish Breakdown**:
1. Yellow consolidation box appears
2. Price breaks below consolidation low
3. Volume > 2x average
4. Price below HTF EMA (if filter enabled)
5. ADX > 20 (if filter enabled)
6. After 3 bars below breakdown level (if false breakout filter on)
7. **Action**: SHORT entry

### 🎚️ Optimization Tips

| Instrument Type | Range Compression | Min Bars | Volume Mult | HTF |
|----------------|------------------|----------|-------------|-----|
| High Vol Crypto | 0.03 (3%) | 10 | 2.0 | 15m |
| Low Vol Stocks | 0.01 (1%) | 20 | 2.5 | 1h |
| Forex Major Pairs | 0.015 (1.5%) | 15 | 1.8 | 15m |

### 📈 Performance Tips
- **Best during low volatility → high volatility transitions**
- **Combine with Volume Profile**: Look for breakouts from LVN (low volume nodes)
- **Use HTF trend filter**: Significantly reduces false breakouts
- **Wait for reentry**: Enable false breakout filter to avoid whipsaws
- **Check news calendar**: Best breakouts occur around earnings/news

### ⚠️ Common Mistakes
- ❌ Trading breakouts without volume confirmation
- ❌ Entering immediately on first candle break (wait for reentry)
- ❌ Ignoring higher timeframe trend
- ❌ Using on low liquidity instruments (spreads kill profits)
- ❌ Not adjusting consolidation parameters for different markets

---

## 4. Market Open Surge

### 📋 Strategy Overview
**File**: `strategies/market_open_surge.pine`
**Type**: Gap Trading / Market Open
**Best Timeframes**: 1m, 5m
**Trading Window**: 9:30-10:00 AM EST ONLY
**Market**: US Equities

### 🎯 When to Use
- US stocks during market open (first 30 minutes)
- Stocks with pre-market activity and gaps
- During earnings season
- News-driven gaps

### ⚙️ Setup Instructions

1. **Add to Chart**
   - Instrument: US stocks (with extended hours data)
   - Timeframe: 5m (or 1m for active scalping)
   - **IMPORTANT**: Enable extended hours in chart settings
   - Add script to chart

2. **Key Settings to Adjust**
   ```
   Trading Session: "0930-1000" (EST) - DO NOT CHANGE unless timezone differs
   Min Gap %: 0.5 (default) - Minimum gap to trade
   Max Gap %: 5.0 (default) - Avoid extreme gaps (too volatile)
   Volume Surge Multiplier: 3.0 (default) - Open volume must be 3x average
   Use Pre-Market High/Low: true - Enables PM level breakouts
   Target Gap Fill: false (default) - If true, targets previous day close
   Close All at 10:00 AM: true - Recommended
   ```

3. **Visual Indicators**
   - **Blue background**: Active trading window (9:30-10:00 EST)
   - **Purple background**: Pre-market session
   - **Gray line**: Previous day close
   - **White crosses**: Today's open price
   - **Green/Red lines**: Pre-market high/low
   - **Shaded box**: Gap area (open to previous close)

### 📊 Interpretation

**Gap Up Continuation** (Long):
- Stock gaps up 0.5-5%
- Price stays above open
- Volume > 3x average
- RSI > 50
- **Action**: LONG

**Gap Down Continuation** (Short):
- Stock gaps down 0.5-5%
- Price stays below open
- Volume > 3x average
- RSI < 50
- **Action**: SHORT

**Gap Fade** (Reversal):
- Gap up BUT price drops below open (fade long → go short)
- Gap down BUT price rallies above open (fade short → go long)
- **Higher risk**: Only take with strong volume

**Pre-Market Breakout**:
- Price breaks above pre-market high → LONG
- Price breaks below pre-market low → SHORT

### 🎚️ Optimization Tips

| Gap Type | Min Gap % | Strategy | Target | Notes |
|----------|-----------|----------|--------|-------|
| Small Gap | 0.5-1.5% | Gap Fill | Prev Close | Mean reversion |
| Medium Gap | 1.5-3.0% | Continuation | 2R | Follow momentum |
| Large Gap | 3.0-5.0% | PM Breakout | 2R | Wait for breakout |
| Extreme Gap | >5% | AVOID | - | Too volatile |

### 📈 Performance Tips
- **Check pre-market volume**: Higher PM volume = more reliable
- **News catalyst**: Best gaps are news-driven (earnings, FDA approval, etc.)
- **Sector momentum**: Check if sector is moving same direction
- **Close before 10 AM**: First 30 min is most volatile, close positions by 10:00
- **Paper trade first**: This strategy is fast-paced and risky

### ⚠️ Common Mistakes
- ❌ Trading without extended hours data (can't see PM levels)
- ❌ Holding positions past 10:00 AM (volatility dies)
- ❌ Trading gaps during low-news days (no catalyst)
- ❌ Using on low-float stocks (too much manipulation)
- ❌ Not checking PM volume (low PM volume = unreliable gaps)
- ❌ Trading extreme gaps >5% (too risky for most traders)

---

## Indicators

## 5. Multi-Timeframe Support/Resistance

### 📋 Indicator Overview
**File**: `indicators/mtf_support_resistance.pine`
**Type**: Support/Resistance Detection
**Purpose**: Auto-plot key levels from multiple timeframes

### 🎯 When to Use
- To find high-probability entry/exit levels
- For confluence with strategy signals
- To set stop losses and take profits
- To identify breakout levels

### ⚙️ Setup Instructions

1. **Add to Chart**
   - Add to any chart
   - Works on all instruments and timeframes

2. **Key Settings to Adjust**
   ```
   Show 5m/15m/1h/4h/Daily Levels: Enable timeframes relevant to your trading
   Pivot Left/Right Bars: 10/10 (default) - Higher = fewer but stronger levels
   Max Levels per Timeframe: 3 (default)
   Touch Proximity %: 0.001 (0.1%) - How close counts as a "touch"
   Min Touches for Display: 2 (default) - Minimum touches to show level
   Show Labels: true
   Show Strength in Labels: true
   ```

3. **Visual Indicators**
   - **Green lines**: Support levels
   - **Red lines**: Resistance levels
   - **Labels**: Show "S" or "R", timeframe, and strength %
   - **Line thickness**: Thicker = stronger level
   - **Opacity**: Darker = stronger, lighter = weaker

### 📊 Interpretation

**Level Strength**:
- **>70% strength**: Very strong level (many touches, recently tested)
- **40-70% strength**: Moderate level
- **<40% strength**: Weak level (old or few touches)

**How to Use**:
1. **Entry confluence**: Enter strategies near strong S/R levels
2. **Stop placement**: Place stops beyond nearest strong level
3. **Target setting**: Take profit at next strong level
4. **Breakout trading**: Watch for breaks of strong levels with volume

**Example**:
```
Price approaching "R 1h (85%)" = Very strong 1h resistance
- If in long: Consider taking profit
- If looking to short: Wait for rejection or break above
- If looking to long: Avoid buying near resistance
```

### 🎚️ Optimization Tips

| Your Timeframe | Show These TF Levels | Pivot Lookback | Max Levels |
|----------------|---------------------|----------------|-----------|
| 1m-5m scalping | 5m, 15m, 1h | 5 | 5 |
| 15m-1h day trading | 15m, 1h, 4h, Daily | 10 | 3 |
| 4h-Daily swing | 4h, Daily, Weekly | 15 | 3 |

---

## 6. Volume Profile Heatmap

### 📋 Indicator Overview
**File**: `indicators/volume_profile_heatmap.pine`
**Type**: Volume Distribution
**Purpose**: Show where most volume traded (support/resistance zones)

### 🎯 When to Use
- To identify high-probability support/resistance
- To find breakout zones (low volume nodes)
- To understand market structure
- For confluence with price action

### ⚙️ Setup Instructions

1. **Add to Chart**
   - Add to any chart
   - Best on timeframes 15m and higher

2. **Key Settings to Adjust**
   ```
   Lookback Bars: 100 (default) - More bars = more historical data
   Number of Price Rows: 24 (default) - More rows = more detail
   Profile Width: 20 bars (default) - Visual width of profile
   Show POC: true (Point of Control)
   Show VAH/VAL: true (Value Area High/Low)
   Value Area %: 70 (default) - 70% of volume defines value area
   Use Heatmap Colors: true
   HVN Threshold: 1.5x average
   LVN Threshold: 0.5x average
   ```

3. **Visual Indicators**
   - **Horizontal bars**: Volume at each price level (red = high, blue = low)
   - **Yellow line**: POC (Point of Control) - highest volume price
   - **Green line**: VAH (Value Area High)
   - **Red line**: VAL (Value Area Low)
   - **Shaded gray**: Value area (70% of volume)
   - **"HVN" labels**: High Volume Nodes (strong S/R)
   - **"LVN" labels**: Low Volume Nodes (breakout zones)

### 📊 Interpretation

**Key Concepts**:

1. **POC (Point of Control)**
   - **Strongest support/resistance** in the lookback period
   - Price often gravitates back to POC (like a magnet)
   - **Trading**: Use POC as target for mean reversion trades

2. **Value Area (VAH/VAL)**
   - Where 70% of volume traded
   - **Above VAH**: Bullish territory (look for longs)
   - **Below VAL**: Bearish territory (look for shorts)
   - **Inside value area**: Range-bound (mean reversion)

3. **HVN (High Volume Nodes)**
   - Strong support/resistance zones
   - **Trading**: Expect bounces at HVN levels

4. **LVN (Low Volume Nodes)**
   - Weak zones, price moves through quickly
   - **Trading**: Potential breakout areas, fast moves

**Trading Scenarios**:

```
Price above VAH + trending up:
→ Bullish, look for long entries on pullbacks to VAH

Price below VAL + trending down:
→ Bearish, look for short entries on rallies to VAL

Price at POC:
→ Neutral, wait for direction or fade extremes back to POC

Price at LVN:
→ Potential breakout zone, look for volume confirmation
```

### 🎚️ Optimization Tips

| Timeframe | Lookback Bars | Price Rows | Use For |
|-----------|--------------|-----------|---------|
| 5m | 100-200 | 24 | Intraday profile |
| 15m | 200-300 | 30 | Day trading |
| 1h | 300-500 | 40 | Swing trading |
| Daily | 100-200 | 50 | Long-term levels |

### 📈 Performance Tips
- **Combine with VWAP**: POC often aligns with VWAP
- **Use for stop placement**: Put stops beyond nearest HVN
- **LVN breakouts**: High probability when volume confirms
- **Reset periodically**: Adjust lookback for current market structure

---

## 7. Advanced Trend Strength

### 📋 Indicator Overview
**File**: `indicators/trend_strength.pine`
**Type**: Trend Analysis
**Purpose**: Determine trend strength and direction

### 🎯 When to Use
- To choose between trend-following and mean-reversion strategies
- To identify trend exhaustion
- To measure market volatility
- To time entries in the direction of strong trends

### ⚙️ Setup Instructions

1. **Add to Chart** (appears in separate pane below price)
   - Add to any chart
   - Best on 15m and higher timeframes

2. **Key Settings to Adjust**
   ```
   ADX Length: 14 (default)
   ADX Smoothing: 14 (default)
   Strong Trend Threshold: 25 (default)
   Very Strong Trend: 50 (default)
   ATR Length: 14 (default)
   Enable Exhaustion Detection: true
   Show DI+/DI- Lines: true
   Show Histogram: true
   ```

3. **Visual Indicators**
   - **White line**: ADX (trend strength)
   - **Green line**: DI+ (bullish directional movement)
   - **Red line**: DI- (bearish directional movement)
   - **Histogram**: Signed trend strength (green = bullish, red = bearish)
   - **Background color**: Green (bullish trend), Red (bearish trend)
   - **⚠ Symbols**: Exhaustion warnings
   - **Table (top right)**: Current trend status

### 📊 Interpretation

**ADX Levels**:
- **ADX > 50**: Very strong trend → Use trend-following strategies
- **ADX 25-50**: Strong trend → Follow the trend
- **ADX < 25**: Weak/no trend → Use mean-reversion strategies

**Directional Movement**:
- **DI+ > DI-**: Bullish trend
- **DI- > DI+**: Bearish trend
- **DI+ crosses above DI-**: Trend change to bullish
- **DI+ crosses below DI-**: Trend change to bearish

**Trend Strength Histogram**:
- **Dark green bars (+50 to +100)**: Very strong uptrend
- **Light green bars (0 to +50)**: Moderate uptrend
- **Dark red bars (-50 to -100)**: Very strong downtrend
- **Light red bars (0 to -50)**: Moderate downtrend

**Exhaustion Signals**:
- **⚠ at top**: Bullish exhaustion (consider taking long profits)
- **⚠ at bottom**: Bearish exhaustion (consider taking short profits)
- **X marks**: RSI divergences (early reversal warning)

### 📈 Strategy Selection Guide

```
ADX > 50 + DI+ > DI-:
→ Use: Momentum Scalper Pro, Breakout Hunter (LONG bias)

ADX > 50 + DI- > DI+:
→ Use: Momentum Scalper Pro, Breakout Hunter (SHORT bias)

ADX < 25:
→ Use: VWAP Reversal, mean reversion strategies

Exhaustion warning in strong trend:
→ Action: Take partial profits, tighten stops
```

### 🎚️ Optimization Tips

| Trading Style | ADX Strong | ADX Very Strong | Use |
|--------------|-----------|----------------|-----|
| Conservative | 30 | 55 | Fewer signals, clearer trends |
| Standard | 25 | 50 | Balanced |
| Aggressive | 20 | 45 | More signals, earlier entries |

---

## 8. Smart Money Flow

### 📋 Indicator Overview
**File**: `indicators/smart_money_flow.pine`
**Type**: Institutional Order Flow
**Purpose**: Track smart money (institutional) activity

### 🎯 When to Use
- To follow institutional money movements
- To identify accumulation/distribution phases
- To detect large orders
- For divergence-based reversal signals

### ⚙️ Setup Instructions

1. **Add to Chart** (appears in separate pane below price)
   - Add to any chart
   - Works on all instruments (best on higher liquidity)

2. **Key Settings to Adjust**
   ```
   MFI Length: 14 (default)
   MFI Overbought: 80 (default)
   MFI Oversold: 20 (default)
   A/D EMA Length: 14 (default)
   Volume MA Length: 20 (default)
   Large Order Multiplier: 2.5 (default) - Volume threshold
   Enable Divergence Detection: true
   Show Accumulation/Distribution Phases: true
   ```

3. **Visual Indicators**
   - **Blue line**: Money Flow Index (MFI)
   - **Orange line**: Smart Money Index (composite)
   - **Histogram**: Net money flow (green = buying, red = selling)
   - **Background colors**: Current phase (green = accumulation, red = distribution)
   - **"BUY"/"SELL" signals**: Smart money entry signals
   - **💰 Symbols**: Large institutional orders detected
   - **"Bull Div"/"Bear Div" labels**: Divergences
   - **Table (top right)**: Current market phase

### 📊 Interpretation

**Money Flow Index (MFI)**:
- **MFI > 80**: Overbought (too much buying, potential reversal down)
- **MFI < 20**: Oversold (too much selling, potential reversal up)
- **MFI 40-60**: Neutral zone

**Smart Money Phases**:

1. **Accumulation** (Green background):
   - Price falling
   - Volume increasing
   - A/D line rising
   - **Meaning**: Smart money buying while retail panics
   - **Action**: Prepare for upward move, look for long entries

2. **Distribution** (Red background):
   - Price rising
   - Volume increasing
   - A/D line falling
   - **Meaning**: Smart money selling while retail buys
   - **Action**: Prepare for downward move, look for short entries or exits

3. **Markup** (Light blue background):
   - Price rising
   - A/D rising
   - MFI > 50
   - **Meaning**: Bullish phase, smart money supporting rally
   - **Action**: Hold longs, add on pullbacks

4. **Markdown** (Light orange background):
   - Price falling
   - A/D falling
   - MFI < 50
   - **Meaning**: Bearish phase, smart money pushing down
   - **Action**: Hold shorts, add on rallies

**Large Order Detection**:
- **💰 at bottom (green)**: Large buy order (follow with long)
- **💰 at top (red)**: Large sell order (follow with short)

**Divergences**:
- **Bull Div**: Price lower low, MFI higher low → Potential reversal up
- **Bear Div**: Price higher high, MFI lower high → Potential reversal down

### 📈 Trading Scenarios

```
Scenario 1: Accumulation Phase + Price near support
→ Action: Look for LONG entries (smart money accumulating)

Scenario 2: Distribution Phase + Price near resistance
→ Action: Look for SHORT entries or exit longs (smart money distributing)

Scenario 3: Large buy order + MFI < 30
→ Action: LONG signal (institutional buying at oversold levels)

Scenario 4: Bearish divergence + MFI > 80
→ Action: Take profit on longs or SHORT (exhaustion signal)
```

### 🎚️ Optimization Tips

| Market | MFI Overbought | MFI Oversold | Phase Length | Notes |
|--------|---------------|-------------|-------------|-------|
| Crypto | 75 | 25 | 15 | More volatile |
| Stocks | 80 | 20 | 20 | Standard |
| Forex | 85 | 15 | 25 | Less volatile |

---

## 9. Market Regime Classifier

### 📋 Indicator Overview
**File**: `indicators/market_regime_classifier.pine`
**Type**: Adaptive Strategy Selection / Market Regime Detection
**Purpose**: Automatically identify current market regime to select optimal trading approach

### 🎯 When to Use
- When uncertain which strategy to apply
- To adapt trading style to current market conditions
- For meta-strategy decision making
- To avoid using wrong strategy in wrong market type

### ⚙️ Setup Instructions

1. **Add to Chart** (appears in separate pane below price)
   - Add to any chart
   - Best on 15m and higher timeframes for regime detection

2. **Key Settings to Adjust**
   ```
   Lookback Period: 20 (default) - More bars = smoother regime detection
   Regime Smoothing: 5 (default) - Higher = less regime switching
   Volatility Threshold: 70 (default percentile)
   ADX Trend Threshold: 25 (default)
   RSI Momentum Threshold: 70 (default)
   Show Regime Table: true
   Show Regime Bar: true - Background coloring
   Show Transitions: true - Markers when regime changes
   Paint Bars by Regime: false - Colors price bars by regime
   ```

3. **Visual Indicators**
   - **Column chart (0-4)**: Current regime number
   - **Regime strength line**: How strong the current regime is
   - **Background colors**:
     - Gray: Range-Bound (0)
     - Blue: Trending (1)
     - Purple: Mean Reverting (2)
     - Red: Volatile (3)
     - Green: Momentum (4)
   - **Info table (top right)**: Regime name, strength, metrics
   - **Triangle signals**: Regime-specific entry/exit signals
   - **Transition markers (→)**: When regime changes

### 📊 The 5 Market Regimes

**1. Range-Bound (Gray - Regime 0)**
- **Characteristics**: Low ADX (<20), narrow price range, oscillating
- **Strategy to use**: VWAP Reversal (fade extremes)
- **Signals**: Buy at lower BB, sell at upper BB
- **Example**: Choppy market, price bouncing between levels

**2. Trending (Blue - Regime 1)**
- **Characteristics**: High ADX (>25), aligned moving averages
- **Strategy to use**: Momentum Scalper Pro, Breakout Hunter (follow trend)
- **Signals**: Buy on MA crossovers (SMA 20 > SMA 50)
- **Example**: Clear uptrend or downtrend with higher highs/lower lows

**3. Mean Reverting (Purple - Regime 2)**
- **Characteristics**: High RSI oscillations, price near BB bands
- **Strategy to use**: VWAP Reversal (counter-trade extremes)
- **Signals**: Buy RSI < 30, sell RSI > 70
- **Example**: Price whipsawing around center, high oscillation count

**4. Volatile (Red - Regime 3)**
- **Characteristics**: High ATR percentile (>70th), erratic price action
- **Strategy to use**: Reduce position size or stay out
- **Signals**: Warning regime - avoid trading or use wide stops
- **Example**: News-driven chaos, flash crashes, high volatility events

**5. Momentum (Green - Regime 4)**
- **Characteristics**: Strong trend + extreme RSI, parabolic moves
- **Strategy to use**: Momentum Scalper Pro (ride the wave)
- **Signals**: Buy on rising ROC, sell on falling ROC
- **Example**: Breakout followed by strong directional move

### 🕐 Multi-Timeframe Usage Strategy

**Critical Concept**: Use a HIGHER timeframe for regime detection than your execution timeframe.

#### Rule of Thumb: 4-12x Higher Timeframe

| Execution Timeframe | Regime Detection Timeframe | Why |
|---------------------|---------------------------|-----|
| 5min | **1H (12x)** or 4H (48x) | Stability, context, avoid noise |
| 15min | 1H or 4H | Reduced whipsaws |
| 1H | 4H or Daily | Macro regime context |

#### Why Higher Timeframe for Regime?

1. **Stability** - 1H regime changes less frequently, avoiding noise/whipsaws
2. **Context** - Gives you the "big picture" market condition
3. **Consistency** - Won't get conflicting regime signals every few bars
4. **Reduced Churn** - Won't switch strategies mid-trade

#### Recommended Setup for 5-Min Trading

**Three-Timeframe Stack:**
1. **4H Chart** - Market Regime Classifier (macro regime - optional)
2. **1H Chart** - Market Regime Classifier (**primary decision**)
3. **5min Chart** - Execute with the appropriate strategy

#### Example Workflow

**Step 1:** Check 1H Market Regime Classifier
- Shows: "Trending" regime (blue)
- ADX: 32 (strong trend)
- Regime Strength: 75%

**Step 2:** Select strategy based on regime
- Trending regime → Use "Momentum Scalper Pro" or "Breakout Hunter"
- Avoid mean reversion strategies

**Step 3:** Execute on 5min chart
- Add Momentum Scalper Pro to 5min chart
- Take trades as signals appear
- Hold until 1H regime changes or target hit

#### When to Use 4H vs 1H for Regime Detection

**Use 1H if:**
- Day trading (hold 30min - 4 hours)
- Want to adapt to intraday regime changes
- Trading volatile instruments (crypto, small caps)
- Active management style

**Use 4H if:**
- Swing trading (hold several hours to days)
- Want maximum stability
- Trading slower-moving instruments (large-cap stocks, major forex pairs)
- Passive management style

#### Pro Tip: Multi-Timeframe Display in Pine Script

You can display the 1H regime ON your 5min chart using `request.security()`:

```pinescript
// Get 1H regime on 5min chart
htfRegime = request.security(syminfo.tickerid, "60", finalRegime)

// Plot it
plot(htfRegime, "1H Regime", color=color.blue, linewidth=3)
```

This way you see the 1H regime context while executing on 5min - best of both worlds!

### 📈 Strategy Selection Based on Regime

```
Regime 0 (Range-Bound):
→ Use: VWAP Reversal
→ Avoid: Breakout Hunter, Momentum strategies

Regime 1 (Trending):
→ Use: Momentum Scalper Pro, Breakout Hunter
→ Avoid: Mean reversion strategies

Regime 2 (Mean Reverting):
→ Use: VWAP Reversal
→ Avoid: Trend-following strategies

Regime 3 (Volatile):
→ Use: Reduce size by 50% or stay out
→ Action: Wait for regime to stabilize

Regime 4 (Momentum):
→ Use: Momentum Scalper Pro, Breakout Hunter
→ Action: Ride the momentum, trail stops
```

### 🎚️ Optimization Tips

| Market Type | Lookback | Smoothing | Vol Threshold | ADX Threshold |
|-------------|----------|-----------|---------------|---------------|
| Crypto (volatile) | 15 | 3 | 75 | 30 |
| Stocks (standard) | 20 | 5 | 70 | 25 |
| Forex (smooth) | 25 | 7 | 65 | 20 |

**Smoothing Adjustment**:
- **Lower smoothing (1-3)**: Faster regime changes, more responsive
- **Higher smoothing (7-10)**: Slower regime changes, more stable

### 📊 Practical Trading Example

**Scenario**: Trading BTCUSDT on 5min chart

**Setup**:
1. Add Market Regime Classifier to 1H chart
2. Observe regime over several hours
3. Current regime: "Trending" (blue, ADX 35)

**Execution**:
1. Switch to 5min chart
2. Add Momentum Scalper Pro strategy
3. Wait for bullish divergence signal
4. Enter long position
5. Hold until:
   - Strategy exit signal, OR
   - 1H regime changes from "Trending" to "Range-Bound" or "Volatile"

**Result**: By using 1H regime to guide 5min execution, you avoid counter-trend trades and align with the dominant market condition.

### ⚠️ Common Mistakes

- ❌ Using same timeframe for regime and execution (too noisy)
- ❌ Ignoring regime signals and forcing trades
- ❌ Switching strategies on every regime bar (use smoothing)
- ❌ Trading during Volatile regime without reducing size
- ❌ Using mean reversion in Trending regime
- ❌ Using trend-following in Range-Bound regime

### 💡 Best Practices

- ✅ Check regime BEFORE entering trades
- ✅ Use 1H regime for 5min trading
- ✅ Increase smoothing to avoid regime whipsaws
- ✅ Reduce position size by 50% during Volatile regime
- ✅ Only trade when regime matches your strategy type
- ✅ Monitor regime transitions for early exit signals

---

## Strategy Combinations

### Combo 1: Trend Following Setup
**Strategies**: Momentum Scalper Pro + Breakout Hunter
**Indicators**: Trend Strength + Smart Money Flow

**When to use**: Strong trending markets (ADX > 30)

**Setup**:
1. Add Trend Strength indicator → Confirm ADX > 30
2. Add Smart Money Flow → Confirm Markup (bullish) or Markdown (bearish) phase
3. Add Momentum Scalper Pro for divergence signals
4. Add Breakout Hunter for consolidation breakouts

**Trading Logic**:
```
LONG Conditions:
- Trend Strength: ADX > 30, DI+ > DI-
- Smart Money: Markup or Accumulation phase
- Entry: Breakout Hunter consolidation breakout OR Momentum Scalper bullish divergence
- Confirmation: Large buy order on Smart Money Flow

SHORT Conditions:
- Trend Strength: ADX > 30, DI- > DI+
- Smart Money: Markdown or Distribution phase
- Entry: Breakout Hunter breakdown OR Momentum Scalper bearish divergence
- Confirmation: Large sell order on Smart Money Flow
```

---

### Combo 2: Range Trading Setup
**Strategies**: VWAP Reversal
**Indicators**: Volume Profile + MTF Support/Resistance

**When to use**: Range-bound markets (ADX < 25)

**Setup**:
1. Add Volume Profile → Identify POC, VAH, VAL
2. Add MTF S/R → Mark key support/resistance levels
3. Add VWAP Reversal strategy

**Trading Logic**:
```
LONG Entry:
- Price at VAL or below
- Price touches VWAP -2σ band
- Price near strong support from MTF S/R
- Volume > 1.2x average
- RSI < 30

SHORT Entry:
- Price at VAH or above
- Price touches VWAP +2σ band
- Price near strong resistance from MTF S/R
- Volume > 1.2x average
- RSI > 70

Targets:
- TP1: VWAP (50% position)
- TP2: Opposite band or POC (remaining 50%)
```

---

### Combo 3: Market Open Breakout
**Strategies**: Market Open Surge
**Indicators**: Volume Profile + Smart Money Flow

**When to use**: US market open (9:30-10:00 AM EST), gap days

**Setup**:
1. Before market open: Add Volume Profile (previous day)
2. Identify pre-market high/low
3. Add Smart Money Flow
4. Add Market Open Surge strategy

**Trading Logic**:
```
Gap Up Scenario:
- Gap > 1.5% above previous close
- Check Volume Profile: Is gap filling to POC or breaking higher?
- Smart Money: Accumulation phase = likely continuation
- Smart Money: Distribution phase = likely gap fill

Entry (Continuation):
- Price holds above open
- Volume > 3x average in first 5 min
- Smart Money shows large buy orders
- Entry: Market Open Surge LONG signal

Entry (Fade):
- Price drops below open (gap fade)
- Distribution phase on Smart Money
- Entry: Market Open Surge SHORT signal
```

---

## Optimization Guide

### Backtesting Best Practices

1. **Initial Backtest** (Broad stroke)
   - Use default settings
   - Run on 1 year of data
   - Check basic metrics:
     - Net profit
     - Profit factor (aim for > 1.5)
     - Max drawdown (should be < 20%)
     - Win rate
     - Total trades (need > 100 for statistical significance)

2. **Optimization Process**
   - **DO**: Test one parameter at a time
   - **DON'T**: Curve-fit (over-optimize)
   - Test parameter ranges:
     - RSI Length: 8, 10, 12, 14, 16
     - ATR Multiplier: 1.0, 1.5, 2.0, 2.5, 3.0
     - Risk:Reward: 1.5, 2.0, 2.5, 3.0

3. **Walk-Forward Analysis**
   - Optimize on 70% of data (in-sample)
   - Test on remaining 30% (out-of-sample)
   - If performance drops significantly out-of-sample → over-fitted

4. **Multi-Market Testing**
   - Test same settings on different instruments
   - Good strategies work across multiple markets
   - If strategy only works on one symbol → likely curve-fit

### Parameter Adjustment Guide

| If You See... | Adjust This | Direction | Why |
|--------------|------------|-----------|-----|
| Too many trades | Volume multiplier, Filters | Increase/Enable | More selective |
| Too few trades | Lookback periods, Filters | Decrease/Disable | More signals |
| Large drawdowns | Stop loss ATR mult | Increase | Wider stops |
| Small wins | Risk:Reward ratio | Increase | Larger targets |
| Low win rate | Entry filters | Enable/Tighten | Quality over quantity |
| High win rate but low profit | Risk:Reward ratio | Increase | Not targeting enough |

---

## Troubleshooting

### Common Issues

**Issue 1: No signals appearing**
- ✅ Check if you're on the correct timeframe
- ✅ Verify instrument has enough liquidity/volume
- ✅ Review filter settings (may be too strict)
- ✅ Check session times (especially Market Open Surge)
- ✅ Ensure extended hours data is enabled (if required)

**Issue 2: Too many signals (overtrading)**
- ✅ Enable trend filters
- ✅ Increase volume multiplier requirements
- ✅ Increase minimum confirmation bars
- ✅ Use higher timeframes

**Issue 3: Strategy not matching backtest results**
- ✅ Commission and slippage settings realistic?
- ✅ Using "calc_on_every_tick = false" (standard)
- ✅ Bar magnifier enabled? (can cause discrepancies)
- ✅ Check if you're trading during correct sessions

**Issue 4: Indicators not displaying**
- ✅ Check max_lines_count and max_boxes_count limits reached
- ✅ Reduce lookback periods
- ✅ Reduce "Max Levels" in MTF S/R
- ✅ TradingView Free plan has indicator limits (max 3)

**Issue 5: Volume Profile not showing**
- ✅ Increase profile width
- ✅ Check if lookback bars is too small
- ✅ Reduce number of price rows
- ✅ TradingView may limit boxes (upgrade to Pro)

**Issue 6: Market Open Surge not working**
- ✅ Enable extended hours data in chart settings
- ✅ Check timezone (should be EST)
- ✅ Verify instrument is US equity
- ✅ Ensure pre-market data is available

### Performance Optimization

**If strategy is too slow**:
- Reduce lookback periods
- Disable some visual elements
- Use higher timeframes
- Reduce max levels/lines in indicators

**If backtest is slow**:
- Reduce date range
- Use "On bar close" instead of "On every tick"
- Disable unnecessary plots

---

## 📞 Support & Resources

### Learning Resources
- [TradingView Pine Script Docs](https://www.tradingview.com/pine-script-docs/)
- [Pine Script Reference](https://www.tradingview.com/pine-script-reference/v5/)
- Repository README.md
- CLAUDE.md (developer guide)

### Getting Help
- Review script comments (detailed explanations inside)
- Check this USAGE_GUIDE.md
- TradingView Pine Script community forum
- Test in paper trading first

---

## ⚠️ Final Disclaimer

**These scripts are for educational purposes only.**

- Past performance does not guarantee future results
- Always paper trade extensively before going live
- Start with small position sizes
- Never risk more than you can afford to lose
- Markets can be irrational and unpredictable
- Consider consulting a licensed financial advisor

**Remember**: The best trading system is one you understand and can follow consistently. Take time to learn each strategy and indicator before trading real money.

---

**Good luck and trade safely! 📊**
