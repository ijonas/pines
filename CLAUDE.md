# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is a Pine Script repository for TradingView day trading indicators and strategies. Pine Script is TradingView's proprietary scripting language (version 5) for creating custom technical indicators and trading strategies.

## File Organization

Scripts are organized into two main categories:

- **Strategies** (`/strategies` directory): Complete trading strategies with entry/exit logic, position sizing, and risk management
- **Indicators** (`/indicators` directory): Technical indicators that provide visual signals and data analysis

## Pine Script Development

### Pine Script Syntax Essentials

- Pine Script uses `//@version=5` at the top of files (current version)
- Indicators use `indicator()` declaration; strategies use `strategy()`
- All scripts must have proper indentation (4 spaces standard)
- Variables are declared with `:=` for reassignment or `=` for initial declaration
- Built-in functions: `ta.` prefix for technical analysis, `math.` for math operations, `strategy.` for strategy functions

### Key Strategy Components

When creating strategies, include:
1. Commission and slippage settings (realistic: 0.1% commission, 2 tick slippage)
2. Initial capital declaration
3. Risk management (stop loss, take profit)
4. Position sizing logic
5. Entry/exit conditions with clear variable names
6. Visual plotting of signals

### Testing Pine Scripts

Pine scripts cannot be run locally. To test:
1. Copy script content
2. Open TradingView Pine Editor (tradingview.com)
3. Paste code into editor
4. Click "Add to Chart" to visualize
5. Use Strategy Tester tab for backtesting results

### Script Documentation Standards

Each script should include:
- Header comment block with name, description, author, version
- Parameter descriptions for all `input()` declarations
- Inline comments for complex logic
- Performance metrics from backtesting (if strategy)
- Recommended timeframes and instruments

## Strategy Backtesting Standards

When evaluating or creating strategies:
- Minimum 1000 trades or 2 years of data
- Profit Factor > 1.5
- Maximum Drawdown < 15-20%
- Win rate appropriate for Risk:Reward ratio (50-70% typical)
- Test across multiple market conditions
- Include realistic costs (commissions, slippage)

## Timeframe Guidelines

- **Scalping**: 1m-5m charts, 5-30 minute holds
- **Day Trading**: 5m-15m charts, 30 min-4 hour holds
- **Swing Entry**: 15m-1h charts, 1-5 day holds

## Available Strategies

### 1. Momentum Scalper Pro (`strategies/momentum_scalper_pro.pine`)
**Core Logic**: RSI divergence detection + volume surge confirmation
- Detects bullish/bearish divergences using pivot highs/lows
- Requires volume to be 1.5x+ average for entries
- Optional EMA trend filter (50 EMA)
- ATR-based dynamic stops with trailing option
- **Best for**: 5m charts, high liquidity stocks, major forex pairs
- **Target Win Rate**: ~65%

### 2. VWAP Reversal Strategy (`strategies/vwap_reversal.pine`)
**Core Logic**: Mean reversion around VWAP with standard deviation bands
- Enters when price touches outer bands (1σ, 2σ, or 3σ)
- Takes profit at VWAP or opposite band
- Session-based VWAP reset (daily/weekly/monthly)
- Optional partial profit taking at VWAP
- **Best for**: Index futures (ES, NQ), large-cap stocks
- **Optimal Timeframes**: 5m, 15m, 1h

### 3. Breakout Hunter (`strategies/breakout_hunter.pine`)
**Core Logic**: Consolidation detection → volume-confirmed breakouts
- Detects consolidation by range compression (<2% of price)
- Requires volume 2x+ average on breakout
- Multi-timeframe confluence (HTF EMA filter)
- False breakout filter (reentry confirmation)
- ADX filter for trend strength
- **Best for**: Momentum stocks, cryptocurrencies
- **Optimal Timeframes**: 5m, 15m, 1h

### 4. Market Open Surge (`strategies/market_open_surge.pine`)
**Core Logic**: First 30 minutes of US market open (9:30-10:00 EST)
- Gap analysis (0.5%-5% overnight gaps)
- Pre-market high/low breakout detection
- Volume surge confirmation (3x average)
- Gap fill vs gap continuation strategies
- **Best for**: US equities only
- **Trading Window**: 9:30-10:00 AM EST
- **Optimal Timeframes**: 1m, 5m

## Available Indicators

### 1. Multi-Timeframe Support/Resistance (`indicators/mtf_support_resistance.pine`)
**Core Logic**: Auto-detect swing highs/lows across multiple timeframes
- Plots support/resistance from 5m/15m/1h/4h/daily
- Strength calculation based on touches and age
- Filters out weak levels (min touches required)
- **Use Case**: Identify key levels for entry/exit confluence

### 2. Volume Profile Heatmap (`indicators/volume_profile_heatmap.pine`)
**Core Logic**: Volume-at-price distribution visualization
- Shows POC (Point of Control - highest volume price)
- Value Area High/Low (70% of volume)
- HVN (High Volume Nodes) - strong S/R
- LVN (Low Volume Nodes) - breakout zones
- **Use Case**: Find high-probability support/resistance and breakout areas

### 3. Advanced Trend Strength (`indicators/trend_strength.pine`)
**Core Logic**: ADX + DI+/DI- + ATR + MA confluence
- ADX > 50: Very strong trend
- ADX 25-50: Strong trend
- ADX < 25: Weak/no trend
- Trend exhaustion warnings (RSI divergence)
- Volatility analysis (ATR expanding/contracting)
- **Use Case**: Determine when to use trend-following vs mean-reversion strategies

### 4. Smart Money Flow (`indicators/smart_money_flow.pine`)
**Core Logic**: Institutional order flow tracking
- Money Flow Index (MFI) for smart money pressure
- Accumulation/Distribution line
- Large order detection (volume spikes)
- Four phases: Accumulation, Distribution, Markup, Markdown
- Divergence detection between price and MFI
- **Use Case**: Follow institutional money movements

### 5. Market Regime Classifier (`indicators/market_regime_classifier.pine`)
**Core Logic**: Automatically identifies current market regime and generates regime-specific signals
- Classifies into 5 regimes: Range-Bound, Trending, Mean Reverting, Volatile, Momentum
- Uses composite scoring: ADX, volatility percentile, RSI oscillations, MA alignment, BB position
- Regime-specific trading signals with visual table display
- Smoothing to avoid regime whipsaws
- **Use Case**: Adaptive trading - know which strategy type to use based on current market conditions

## Strategy Selection Guide

**Choose based on market conditions:**

| Market Condition | Recommended Strategy | Complementary Indicators |
|-----------------|---------------------|-------------------------|
| Strong trend, high volatility | Momentum Scalper Pro, Breakout Hunter | Trend Strength, Smart Money Flow |
| Range-bound, choppy | VWAP Reversal | Volume Profile, MTF S/R |
| Market open (US stocks) | Market Open Surge | Volume Profile, Smart Money Flow |
| Consolidation before breakout | Breakout Hunter | MTF S/R, Volume Profile |
| Uncertain market regime | Market Regime Classifier | All indicators (meta-strategy) |

## Recommended Instruments by Strategy Type

- **Momentum Scalper Pro**: High liquidity stocks, major forex pairs (EUR/USD, GBP/USD)
- **VWAP Reversal**: Index futures (ES, NQ, YM), large-cap stocks (AAPL, MSFT, TSLA)
- **Breakout Hunter**: Momentum stocks, cryptocurrencies (BTC, ETH), small-cap growth stocks
- **Market Open Surge**: US equities with pre-market activity and gaps

## Risk Management Principles

All strategies incorporate:
- Maximum 2% risk per trade
- ATR-based dynamic stop losses (typically 1.5-2.0 ATR)
- Risk:Reward ratios of 1:2 to 1:3
- Position sizing calculated from account risk percentage
- Optional multiple take-profit levels (scale out)
- Commission: 0.1% (stocks/forex), 0.06% (crypto perpetuals)
- Slippage: 2-3 ticks

## Common Pine Script Patterns in This Repository

### Entry Template
```pinescript
longCondition = <indicator_signal> and <volume_filter> and <trend_filter> and strategy.position_size == 0
if longCondition
    strategy.entry("Long", strategy.long)
```

### Exit Template with Multiple TPs
```pinescript
if strategy.position_size > 0
    strategy.exit("TP1", "Long", limit=tp1, qty_percent=33)
    strategy.exit("TP2", "Long", limit=tp2, qty_percent=33)
    strategy.exit("TP3", "Long", stop=sl, limit=tp3)
```

### Volume Confirmation Pattern
```pinescript
volumeMA = ta.sma(volume, 20)
volumeSurge = volume > (volumeMA * 1.5)
```

### ATR-Based Stop Loss Pattern
```pinescript
atr = ta.atr(14)
stopLoss = close - (atr * 2.0)  // For longs
```
