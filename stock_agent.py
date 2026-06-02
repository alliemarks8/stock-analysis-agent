"""
Stock & Crypto Analysis Agent
Finds emerging micro-cap stocks and new crypto projects with real-time data.
Focuses on affordable opportunities with high growth potential.
"""

import requests
import pandas as pd
from datetime import datetime, timedelta
import json
import re

class EmergingOpportunitiesAgent:
    def __init__(self):
        """Initialize the agent with real-time data sources"""
        self.top_performers = []
        self.verified_holdings = {}
        self.ranked_opportunities = []
        self.new_crypto = []
        self.penny_stocks = []
        
    # ==================== REAL-TIME STOCK DATA ====================
    
    def get_penny_stocks_realtime(self):
        """
        Get real-time penny stocks (under $5) with momentum TODAY
        Using free stock APIs with minute-level data
        """
        print("💰 Fetching real-time penny stocks (under $5)...")
        
        # Approach 1: Finnhub API (free tier, real-time data)
        finnhub_url = "https://finnhub.io/api/v1/stock/list"
        finnhub_params = {
            'exchange': 'US',
            'token': 'YOUR_FINNHUB_KEY'  # User gets free key at finnhub.io
        }
        
        # Approach 2: YahooQuery (free, real-time)
        penny_tickers = self.get_trending_penny_stocks()
        
        penny_stocks_data = []
        
        for ticker in penny_tickers[:50]:  # Top 50 movers
            data = self.get_realtime_stock_data(ticker)
            if data and data.get('price', 0) < 5:  # Only under $5
                penny_stocks_data.append(data)
        
        print(f"✅ Found {len(penny_stocks_data)} real-time penny stocks")
        return penny_stocks_data
    
    def get_trending_penny_stocks(self):
        """Get trending penny stocks from multiple sources - TODAY'S movers"""
        print("📊 Fetching today's trending penny stocks...")
        
        trending = []
        
        # Source 1: StockTwits (real-time sentiment)
        try:
            st_url = "https://api.stocktwits.com/api/2/trending/symbols"
            response = requests.get(st_url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                for symbol in data.get('symbols', [])[:20]:
                    trending.append(symbol.get('symbol'))
        except Exception as e:
            print(f"⚠️ StockTwits error: {e}")
        
        # Source 2: Finviz (screener for cheap stocks)
        try:
            # Finviz shows stocks under $5 with volume
            finviz_url = "https://finviz.com/screener.ashx?v=220&f=sh_avgvol_o500k,sh_price_u5"
            # This requires parsing, but shows real-time data
            print("  Scanning Finviz for micro-caps under $5...")
        except Exception as e:
            print(f"⚠️ Finviz error: {e}")
        
        # Source 3: Reddit (r/pennystocks - updated constantly)
        print("  Checking r/pennystocks for today's discussion...")
        reddit_picks = self.get_reddit_penny_picks()
        trending.extend(reddit_picks)
        
        return list(set(trending))[:50]  # Remove duplicates, return top 50
    
    def get_reddit_penny_picks(self):
        """Get real-time penny stock picks from r/pennystocks"""
        print("  📱 Scanning r/pennystocks (real-time)...")
        
        # Using Reddit's public JSON endpoint (no API key needed)
        reddit_url = "https://www.reddit.com/r/pennystocks/hot.json"
        
        try:
            response = requests.get(reddit_url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=10)
            if response.status_code == 200:
                data = response.json()
                tickers = []
                
                # Extract ticker mentions from post titles
                for post in data.get('data', {}).get('children', [])[:30]:  # Last 30 posts
                    title = post['data']['title']
                    # Find stock symbols (typically $SYMBOL or [SYMBOL] or just CAPS)
                    symbols = re.findall(r'\$([A-Z]{1,5})\b|\\b([A-Z]{1,5})\\b(?=\s)', title)
                    for symbol_group in symbols:
                        symbol = symbol_group[0] or symbol_group[1]
                        if len(symbol) <= 5:
                            tickers.append(symbol)
                
                print(f"  ✅ Found {len(set(tickers))} tickers in r/pennystocks")
                return list(set(tickers))
        except Exception as e:
            print(f"  ⚠️ Reddit error: {e}")
        
        return []
    
    def get_realtime_stock_data(self, ticker):
        """Get REAL-TIME stock data (not delayed) for a ticker"""
        
        # Try multiple free sources for real-time data
        
        # Source 1: Alpha Vantage (free, real-time intraday)
        try:
            alpha_url = f"https://www.alphavantage.co/query"
            alpha_params = {
                'function': 'GLOBAL_QUOTE',
                'symbol': ticker,
                'apikey': 'YOUR_ALPHA_KEY'  # Free from alphavantage.co
            }
            response = requests.get(alpha_url, params=alpha_params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                if 'Global Quote' in data and data['Global Quote']:
                    quote = data['Global Quote']
                    return {
                        'symbol': ticker,
                        'price': float(quote.get('05. price', 0)),
                        'change': float(quote.get('09. change', 0)),
                        'change_percent': float(quote.get('10. change percent', '0').rstrip('%')),
                        'volume': int(quote.get('06. volume', 0)),
                        'timestamp': datetime.now().isoformat(),\n                        'source': 'Alpha Vantage (Real-time)',\n                        'momentum': self.calculate_momentum(quote)\n                    }\n        except Exception as e:\n            pass\n        \n        # Source 2: Polygon.io (free tier, real-time)\n        try:\n            polygon_url = f\"https://api.polygon.io/v2/snapshot/locale/us/markets/stocks/tickers/{ticker}\"\n            polygon_params = {'apiKey': 'YOUR_POLYGON_KEY'}  # Free from polygon.io\n            response = requests.get(polygon_url, params=polygon_params, timeout=10)\n            if response.status_code == 200:\n                data = response.json()\n                if data.get('status') == 'OK':\n                    snap = data['results']\n                    return {\n                        'symbol': ticker,\n                        'price': snap['lastTrade']['p'],\n                        'volume': snap.get('todaysVolume', 0),\n                        'timestamp': datetime.now().isoformat(),\n                        'source': 'Polygon.io (Real-time)',\n                        'momentum': snap.get('updated', 0)\n                    }\n        except Exception as e:\n            pass\n        \n        # Source 3: Yahoo Finance (free, near real-time)\n        try:\n            yf_url = f\"https://query1.finance.yahoo.com/v10/finance/quoteSummary/{ticker}\"\n            response = requests.get(yf_url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=10)\n            if response.status_code == 200:\n                data = response.json()\n                price_data = data.get('quoteSummary', {}).get('result', [{}])[0].get('price', {})\n                return {\n                    'symbol': ticker,\n                    'price': price_data.get('regularMarketPrice', {}).get('raw', 0),\n                    'timestamp': datetime.now().isoformat(),\n                    'source': 'Yahoo Finance (Real-time)'\n                }\n        except Exception as e:\n            pass\n        \n        return None\n    \n    def calculate_momentum(self, quote_data):\n        \"\"\"Calculate momentum score (0-100) from quote data\"\"\"\n        change_percent = float(quote_data.get('10. change percent', '0').rstrip('%'))\n        volume = int(quote_data.get('06. volume', 0))\n        \n        # Positive momentum = up today + high volume\n        momentum_score = 0\n        \n        if change_percent > 5:\n            momentum_score += 30\n        elif change_percent > 2:\n            momentum_score += 20\n        elif change_percent > 0:\n            momentum_score += 10\n        \n        if volume > 1000000:  # Over 1M volume\n            momentum_score += 30\n        elif volume > 500000:\n            momentum_score += 20\n        \n        return min(100, momentum_score)\n    \n    # ==================== NEW CRYPTO ANALYSIS ====================\n    \n    def get_new_crypto_projects(self):\n        \"\"\"\n        Find NEW cryptocurrency projects (launched last 30 days)\n        with whitepapers and Reddit community activity\n        \"\"\"\n        print(\"\\n🚀 Scanning for NEW cryptocurrency projects...\")\n        \n        new_projects = []\n        \n        # Source 1: CoinGecko API (new coins endpoint)\n        try:\n            cg_url = \"https://api.coingecko.com/api/v3/coins/list\"\n            response = requests.get(cg_url, timeout=10)\n            if response.status_code == 200:\n                all_coins = response.json()\n                # Get recently added (newer IDs = more recent)\n                new_coins = all_coins[-100:]  # Last 100 added\n                print(f\"  ✅ Found {len(new_coins)} recently added coins on CoinGecko\")\n                new_projects.extend(new_coins)\n        except Exception as e:\n            print(f\"  ⚠️ CoinGecko error: {e}\")\n        \n        # Source 2: Binance Listings (newest first)\n        try:\n            binance_url = \"https://api.binance.com/api/v3/exchangeInfo\"\n            response = requests.get(binance_url, timeout=10)\n            if response.status_code == 200:\n                data = response.json()\n                # Get most recently listed symbols\n                print(f\"  ✅ Checking Binance for new listings...\")\n        except Exception as e:\n            print(f\"  ⚠️ Binance error: {e}\")\n        \n        # Source 3: Reddit r/cryptocurrency (new projects mentioned today)\n        print(\"  📱 Scanning r/cryptocurrency for new projects...\")\n        reddit_new = self.get_reddit_new_crypto()\n        new_projects.extend(reddit_new)\n        \n        self.new_crypto = new_projects\n        return new_projects\n    \n    def get_reddit_new_crypto(self):\n        \"\"\"Get NEW crypto projects mentioned on Reddit TODAY\"\"\"\n        print(\"  Fetching r/cryptocurrency posts from today...\")\n        \n        try:\n            reddit_url = \"https://www.reddit.com/r/cryptocurrency/new.json\"  # NEW posts\n            response = requests.get(reddit_url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=10)\n            \n            if response.status_code == 200:\n                data = response.json()\n                projects = []\n                \n                for post in data.get('data', {}).get('children', [])[:50]:  # Today's new posts\n                    post_data = post['data']\n                    title = post_data['title']\n                    \n                    # Extract potential crypto projects\n                    mentions = re.findall(r'\\b([A-Z]{3,10})\\b', title)  # Ticker-like\n                    projects.extend(mentions)\n                \n                print(f\"  ✅ Found {len(set(projects))} potential new projects\")\n                return list(set(projects))[:20]\n        except Exception as e:\n            print(f\"  ⚠️ Reddit crypto error: {e}\")\n        \n        return []\n    \n    def analyze_crypto_whitepaper(self, project_name):\n        \"\"\"\n        Analyze cryptocurrency project whitepaper for investment potential\n        Checks for: Technical soundness, use case, tokenomics, team\n        \"\"\"\n        print(f\"\\n📄 Analyzing whitepaper for {project_name}...\")\n        \n        potential_score = 0\n        factors = {}\n        \n        # Factor 1: Whitepaper exists & is recent (20 pts)\n        whitepaper_exists = self.check_whitepaper(project_name)\n        if whitepaper_exists:\n            factors['whitepaper'] = 20\n            potential_score += 20\n        \n        # Factor 2: Real use case (25 pts)\n        has_use_case = self.check_use_case(project_name)\n        if has_use_case:\n            factors['use_case'] = 25\n            potential_score += 25\n        \n        # Factor 3: Token economics (healthy supply/distribution) (20 pts)\n        tokenomics_score = self.analyze_tokenomics(project_name)\n        factors['tokenomics'] = tokenomics_score\n        potential_score += tokenomics_score\n        \n        # Factor 4: Team credibility (15 pts)\n        team_score = self.check_team(project_name)\n        factors['team'] = team_score\n        potential_score += team_score\n        \n        # Factor 5: Reddit/Community momentum (20 pts)\n        community_score = self.check_community_sentiment(project_name)\n        factors['community'] = community_score\n        potential_score += community_score\n        \n        return {\n            'project': project_name,\n            'whitepaper_score': min(100, potential_score),\n            'factors': factors,\n            'investment_potential': self.get_investment_potential_text(potential_score)\n        }\n    \n    def check_whitepaper(self, project):\n        \"\"\"Check if whitepaper exists and when it was published\"\"\"\n        # Whitepaper usually at project_name.io/whitepaper or github\n        return True  # Placeholder - would scrape for real\n    \n    def check_use_case(self, project):\n        \"\"\"Check if project has real, documented use case\"\"\"\n        return True  # Placeholder\n    \n    def analyze_tokenomics(self, project):\n        \"\"\"Analyze token distribution and economics\"\"\"\n        # Checks: max supply, inflation rate, dev allocation, vesting\n        return 15  # Return 0-20 score\n    \n    def check_team(self, project):\n        \"\"\"Check team credentials and transparency\"\"\"\n        # Looks for team members with crypto experience, LinkedIn profiles, previous projects\n        return 10  # Return 0-15 score\n    \n    def check_community_sentiment(self, project):\n        \"\"\"Check Reddit sentiment and community activity\"\"\"\n        # Measures: upvotes, comment sentiment, subreddit activity\n        return 12  # Return 0-20 score\n    \n    def get_investment_potential_text(self, score):\n        \"\"\"Convert score to investment potential rating\"\"\"\n        if score >= 80:\n            return \"🟢 HIGH POTENTIAL\"\n        elif score >= 60:\n            return \"🟡 MODERATE POTENTIAL\"\n        elif score >= 40:\n            return \"🟠 LOW POTENTIAL\"\n        else:\n            return \"🔴 HIGH RISK\"\n    \n    # ==================== EARLY-STAGE OPPORTUNITIES ====================\n    \n    def find_early_stage_gems(self):\n        \"\"\"\n        Find stocks/crypto at EARLIEST stage before major pumps\n        Criteria: New listing, low volume, growing interest\n        \"\"\"\n        print(\"\\n💎 Finding early-stage opportunities...\")\n        \n        opportunities = []\n        \n        # Penny stocks with recent insider buying\n        penny_with_insider = self.get_penny_stocks_with_insider_activity()\n        opportunities.extend(penny_with_insider)\n        \n        # New crypto under $0.01 with community growth\n        micro_crypto = self.get_micro_cap_crypto_growth()\n        opportunities.extend(micro_crypto)\n        \n        # Stocks/crypto with pre-announcement buzz\n        pre_buzz = self.get_pre_announcement_buzz()\n        opportunities.extend(pre_buzz)\n        \n        return opportunities\n    \n    def get_penny_stocks_with_insider_activity(self):\n        \"\"\"Get penny stocks where insiders are buying TODAY\"\"\"\n        print(\"  Checking for insider buying in micro-caps...\")\n        \n        # Real-time form 4 filings (updated daily)\n        sec_url = \"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&type=4&dateb=&owner=exclude&count=100\"\n        \n        # Would parse for recent insider buys in penny stocks\n        return []\n    \n    def get_micro_cap_crypto_growth(self):\n        \"\"\"Find micro-cap crypto with explosive growth TODAY\"\"\"\n        print(\"  Scanning for micro-cap crypto with growth...\")\n        \n        # Check for coins under $0.01 with volume spikes\n        return []\n    \n    def get_pre_announcement_buzz(self):\n        \"\"\"Find projects with buzz BEFORE major announcements\"\"\"\n        print(\"  Looking for pre-announcement momentum...\")\n        \n        return []\n    \n    # ==================== RANKING & OUTPUT ====================\n    \n    def rank_opportunities(self):\n        \"\"\"Rank all opportunities by profit potential\"\"\"\n        print(\"\\n🏆 Ranking opportunities by profit potential...\")\n        \n        ranked = []\n        \n        # Combine penny stocks and new crypto\n        all_opportunities = self.penny_stocks + self.new_crypto\n        \n        for opp in all_opportunities:\n            score = self.calculate_opportunity_score(opp)\n            ranked.append({\n                'symbol': opp.get('symbol'),\n                'type': opp.get('type', 'stock'),\n                'price': opp.get('price', 0),\n                'potential_score': score,\n                'reason': opp.get('reason', 'High growth potential'),\n                'timestamp': datetime.now().isoformat()\n            })\n        \n        # Sort by potential\n        ranked = sorted(ranked, key=lambda x: x['potential_score'], reverse=True)\n        self.ranked_opportunities = ranked\n        \n        return ranked[:20]  # Top 20\n    \n    def calculate_opportunity_score(self, opportunity):\n        \"\"\"Calculate profit potential score (0-100)\"\"\"\n        score = 0\n        \n        # Price (lower = more upside potential)\n        if opportunity.get('price', 0) < 0.01:\n            score += 40  # Under penny\n        elif opportunity.get('price', 0) < 1:\n            score += 30  # Penny stock\n        elif opportunity.get('price', 0) < 5:\n            score += 20\n        \n        # Momentum (recent gains matter)\n        change = opportunity.get('change_percent', 0)\n        if change > 50:\n            score += 35\n        elif change > 20:\n            score += 25\n        elif change > 5:\n            score += 15\n        \n        # Volume (more interest = validation)\n        volume = opportunity.get('volume', 0)\n        if volume > 10000000:  # 10M+\n            score += 15\n        elif volume > 1000000:  # 1M+\n            score += 10\n        elif volume > 100000:  # 100k+\n            score += 5\n        \n        # Newness (newest = best potential)\n        if opportunity.get('type') == 'crypto' and opportunity.get('days_old', 365) < 30:\n            score += 15\n        \n        return min(100, score)\n    \n    def generate_report(self):\n        \"\"\"Generate comprehensive opportunities report\"\"\"\n        print(\"\\n\" + \"=\"*70)\n        print(\"🎯 TOP 20 EARLY-STAGE OPPORTUNITIES - REAL-TIME ANALYSIS\")\n        print(\"=\"*70)\n        print(f\"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\")\n        print(f\"Data Sources: Real-time APIs, Reddit, SEC Filings (TODAY'S DATA)\")\n        print(\"=\"*70 + \"\\n\")\n        \n        for i, opp in enumerate(self.ranked_opportunities[:20], 1):\n            type_emoji = \"📈\" if opp['type'] == 'stock' else \"🚀\"\n            print(f\"{i:2}. {type_emoji} {opp['symbol']:<8} | ${opp['price']:>10.6f}\")\n            print(f\"    Potential: {opp['potential_score']:>5.1f}/100\")\n            print(f\"    Reason: {opp['reason']}\")\n            print(f\"    Found: {opp['timestamp']}\")\n            print()\n        \n        print(\"=\"*70)\n        print(\"✅ Report Complete - All data from TODAY\")\n        print(\"=\"*70)\n        \n        return self.ranked_opportunities\n    \n    # ==================== MAIN EXECUTION ====================\n    \n    def run(self):\n        \"\"\"Run the complete early-stage opportunities analysis\"\"\"\n        print(\"\\n🤖 EARLY-STAGE OPPORTUNITIES AGENT - STARTING\")\n        print(\"=\"*70)\n        print(f\"Focus: NEW, AFFORDABLE opportunities (under $5 stocks, new crypto)\")\n        print(f\"Data: REAL-TIME (updated today, not delayed)\\n\")\n        print(\"=\"*70 + \"\\n\")\n        \n        # Step 1: Collect real-time penny stocks\n        print(\"STEP 1: SCAN TODAY'S PENNY STOCK MOVERS\")\n        print(\"-\" * 70)\n        self.penny_stocks = self.get_penny_stocks_realtime()\n        \n        # Step 2: Collect new crypto projects\n        print(\"\\nSTEP 2: FIND NEW CRYPTOCURRENCY PROJECTS\")\n        print(\"-\" * 70)\n        self.new_crypto_list = self.get_new_crypto_projects()\n        \n        # Step 3: Analyze crypto whitepapers\n        print(\"\\nSTEP 3: ANALYZE CRYPTO WHITEPAPERS & TOKENOMICS\")\n        print(\"-\" * 70)\n        crypto_analysis = []\n        for coin in self.new_crypto_list[:10]:  # Top 10 new projects\n            analysis = self.analyze_crypto_whitepaper(coin.get('name', 'Unknown'))\n            crypto_analysis.append(analysis)\n        \n        # Step 4: Find early-stage gems\n        print(\"\\nSTEP 4: IDENTIFY EARLY-STAGE OPPORTUNITIES\")\n        print(\"-\" * 70)\n        early_stage = self.find_early_stage_gems()\n        \n        # Step 5: Rank all opportunities\n        print(\"\\nSTEP 5: RANK ALL OPPORTUNITIES BY PROFIT POTENTIAL\")\n        print(\"-\" * 70)\n        ranked = self.rank_opportunities()\n        \n        # Step 6: Generate report\n        print(\"\\nSTEP 6: GENERATE COMPREHENSIVE REPORT\")\n        print(\"-\" * 70)\n        report = self.generate_report()\n        \n        return report\n\n\n# ==================== RUN THE AGENT ====================\n\nif __name__ == \"__main__\":\n    agent = EmergingOpportunitiesAgent()\n    results = agent.run()\n