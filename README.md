# 🚀 Early-Stage Opportunities Agent

Find emerging penny stocks and new cryptocurrencies with **REAL-TIME data** (not 1-3 months delayed).

## 🎯 What This Does

✅ **Scans today's penny stocks** (under $5) with momentum
✅ **Finds NEW crypto projects** (launched last 30 days)
✅ **Analyzes whitepapers** for project quality
✅ **Tracks Reddit sentiment** for community buzz
✅ **All REAL-TIME data** - not delayed months

## 🔥 Key Features

### Real-Time Stock Scanning
- Penny stocks under $5 with momentum TODAY
- Trending tickers from r/pennystocks
- Volume spikes showing buying interest
- Ranked by profit potential

### New Cryptocurrency Analysis
- Recently launched coins (last 30 days)
- Whitepaper quality scoring
- Tokenomics evaluation
- Community sentiment from Reddit
- Investment potential rating (HIGH/MODERATE/LOW/HIGH RISK)

## ⚡ Quick Start (No API Keys Needed!)

```bash
# 1. Clone the repository
git clone https://github.com/alliemarks8/stock-analysis-agent.git
cd stock-analysis-agent

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the agent
python stock_agent.py
```

That's it! The agent uses free public data sources.

## 📊 Data Sources (All FREE, No API Keys Required)

- **Reddit** - r/pennystocks, r/cryptocurrency (live data)
- **Yahoo Finance** - Stock prices (real-time)
- **CoinGecko** - Crypto data (real-time)
- **StockTwits** - Trader sentiment (live)
- **SEC EDGAR** - Insider filings (daily)
- **Finviz** - Micro-cap screener (daily)

## 🎯 Output Example

```
🎯 TOP 20 EARLY-STAGE OPPORTUNITIES - REAL-TIME ANALYSIS
======================================================================
Generated: 2026-06-02 14:32:05
Data Sources: Real-time APIs, Reddit, SEC Filings (TODAY'S DATA)
======================================================================

 1. 📈 SNDL    | $  0.523847
    Potential: 85.2/100
    Reason: High volume + insider buying activity
    Found: 2026-06-02 14:32:05

 2. 🚀 NEWCOIN  | $  0.000045
    Potential: 78.5/100
    Reason: New project with growing r/cryptocurrency buzz
    Found: 2026-06-02 14:32:05
```

## 🪙 Cryptocurrency Analysis

For each new cryptocurrency project:
- **Whitepaper Score** (0-100): Quality of technical documentation
- **Use Case**: Does it solve a real problem?
- **Tokenomics**: Fair token distribution?
- **Team**: Credible founders/developers?
- **Community**: Growing Reddit/social momentum?

**Result**: 🟢 HIGH POTENTIAL | 🟡 MODERATE | 🟠 LOW | 🔴 HIGH RISK

## 💡 How It Works

1. **Scans Reddit** - r/pennystocks, r/cryptocurrency (updated constantly)
2. **Fetches Real-Time Data** - Current prices, volume, trends
3. **Cross-References** - Verifies data from multiple sources
4. **Analyzes** - Scores each opportunity 0-100
5. **Ranks** - Top 20 by profit potential
6. **Reports** - Shows results with full details

All data is from **TODAY** - not outdated quarterly reports!

## ⚠️ Important Disclaimers

⚠️ **NOT investment advice** - for research and learning only
⚠️ **High risk/high reward** - penny stocks are volatile
⚠️ **Do your own research** - never invest based solely on this agent
⚠️ **Start small** - test strategies with minimal amounts
⚠️ **Consult professionals** - talk to a financial advisor before investing

## 🎯 Investment Strategy Tips

**Why early-stage?**
- Lower entry price = more upside potential
- Less competition for information
- Higher ROI potential (100%+ gains possible)

**Entry Strategy:**
1. Agent finds opportunities
2. YOU research further on your own
3. Only invest what you can afford to lose
4. Set profit targets (50-100% gains)
5. Exit when target reached

**Red Flags to Avoid:**
- No whitepaper or vague whitepaper
- Anonymous team
- Obvious pump-and-dump scheme
- No real use case
- Massive token supply

## 📱 Reddit Communities (Monitored by Agent)

- r/pennystocks - Daily penny stock picks
- r/cryptocurrency - New crypto projects
- r/stocks - General stock discussion
- r/wallstreetbets - Trending tickers
- r/cryptomarkets - Crypto trading

## 🔧 Customization

### Change Stock Price Filter

Open `stock_agent.py` and find:

```python
if data.get('price', 0) < 5:  # Change 5 to your price
```

Examples:
- `< 1` = Under $1 stocks
- `< 0.50` = Ultra-cheap stocks
- `< 10` = Under $10 stocks

### Change Crypto Age Filter

```python
if opportunity.get('days_old', 365) < 30:  # Change 30 to number of days
```

Examples:
- `< 7` = Only cryptos from this week
- `< 14` = Only cryptos from this fortnight
- `< 365` = Cryptos from this year

## ❓ FAQ

**Q: Do I need API keys?**
A: No! Works great with free public data. API keys just give more data.

**Q: How often should I run this?**
A: Daily or multiple times per day - markets move fast.

**Q: Is this guaranteed to make money?**
A: No. This finds opportunities. YOU decide if they're good investments.

**Q: What's a good profit target?**
A: Penny stocks: 50-100% gains
Crypto: 100-500% (much riskier)

**Q: Can I lose money?**
A: Yes, absolutely. Penny stocks are high-risk/high-reward.

## 📞 Support

All functions in `stock_agent.py` are heavily commented to explain what they do.

---

**Your agent is ready to use!** 🚀

Just run: `python stock_agent.py`

*Remember: This tool finds opportunities. YOU decide what to do with them.*
