import threading
import time
import logging
from flask import Flask, render_template, jsonify
from scrapers import PinnacleScraper, DraftKingsScraper, CircaScraper, FanDuelScraper
from odds_comparator import OddsComparator
from config import SCRAPE_INTERVAL_MINUTES
import schedule

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Global variables to store odds data
odds_comparator = OddsComparator()
latest_comparisons = []
latest_arbitrage = []
latest_stats = {}

def scrape_all_odds():
    """Scrape odds from all sportsbooks"""
    global latest_comparisons, latest_arbitrage, latest_stats
    
    logger.info("Starting odds scraping...")
    
    # Initialize scrapers
    scrapers = [
        PinnacleScraper(),
        DraftKingsScraper(),
        CircaScraper(),
        FanDuelScraper()
    ]
    
    # Clear previous data
    odds_comparator.odds_data = []
    
    # Scrape from each sportsbook
    for scraper in scrapers:
        try:
            logger.info(f"Scraping {scraper.name}...")
            odds_data = scraper.scrape_odds()
            odds_comparator.add_odds_data(odds_data)
            logger.info(f"Scraped {len(odds_data)} odds from {scraper.name}")
        except Exception as e:
            logger.error(f"Error scraping {scraper.name}: {e}")
    
    # Compare odds
    comparisons = odds_comparator.compare_odds()
    arbitrage_ops = odds_comparator.get_arbitrage_opportunities()
    stats = odds_comparator.get_summary_stats()
    
    # Update global variables
    latest_comparisons = comparisons
    latest_arbitrage = arbitrage_ops
    latest_stats = stats
    
    logger.info(f"Scraping complete. Found {len(comparisons)} comparisons and {len(arbitrage_ops)} arbitrage opportunities")

def run_scheduler():
    """Run the scheduler in a separate thread"""
    schedule.every(SCRAPE_INTERVAL_MINUTES).minutes.do(scrape_all_odds)
    
    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html', 
                         comparisons=latest_comparisons,
                         arbitrage=latest_arbitrage,
                         stats=latest_stats)

@app.route('/api/comparisons')
def api_comparisons():
    """API endpoint for odds comparisons"""
    return jsonify(latest_comparisons)

@app.route('/api/arbitrage')
def api_arbitrage():
    """API endpoint for arbitrage opportunities"""
    return jsonify(latest_arbitrage)

@app.route('/api/stats')
def api_stats():
    """API endpoint for summary statistics"""
    return jsonify(latest_stats)

@app.route('/api/refresh')
def api_refresh():
    """Manually trigger a refresh of odds data"""
    scrape_all_odds()
    return jsonify({'status': 'success', 'message': 'Odds refreshed'})

if __name__ == '__main__':
    # Run initial scrape
    scrape_all_odds()
    
    # Start scheduler in background thread
    scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
    scheduler_thread.start()
    
    # Start Flask app
    app.run(host='0.0.0.0', port=5000, debug=False)
