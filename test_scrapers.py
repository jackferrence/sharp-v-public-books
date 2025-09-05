#!/usr/bin/env python3
"""
Test script to verify scrapers are working correctly
"""

import logging
from scrapers import PinnacleScraper, DraftKingsScraper, CircaScraper, FanDuelScraper
from odds_comparator import OddsComparator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_scraper(scraper_class, name):
    """Test a single scraper"""
    logger.info(f"Testing {name} scraper...")
    
    try:
        scraper = scraper_class()
        odds_data = scraper.scrape_odds()
        
        logger.info(f"{name}: Found {len(odds_data)} odds")
        
        if odds_data:
            logger.info(f"Sample data: {odds_data[0]}")
        
        return odds_data
    except Exception as e:
        logger.error(f"Error testing {name}: {e}")
        return []

def main():
    """Test all scrapers"""
    logger.info("Starting scraper tests...")
    
    # Test each scraper
    scrapers = [
        (PinnacleScraper, "Pinnacle"),
        (DraftKingsScraper, "DraftKings"),
        (CircaScraper, "Circa"),
        (FanDuelScraper, "FanDuel")
    ]
    
    all_odds = []
    
    for scraper_class, name in scrapers:
        odds_data = test_scraper(scraper_class, name)
        all_odds.extend(odds_data)
    
    # Test odds comparison
    if all_odds:
        logger.info("Testing odds comparison...")
        
        comparator = OddsComparator()
        comparator.add_odds_data(all_odds)
        
        comparisons = comparator.compare_odds()
        arbitrage_ops = comparator.get_arbitrage_opportunities()
        stats = comparator.get_summary_stats()
        
        logger.info(f"Comparisons: {len(comparisons)}")
        logger.info(f"Arbitrage opportunities: {len(arbitrage_ops)}")
        logger.info(f"Stats: {stats}")
        
        if arbitrage_ops:
            logger.info("Arbitrage opportunities found:")
            for opp in arbitrage_ops:
                logger.info(f"  - {opp['matchup']}: {opp['opportunity']} ({opp['edge']}% edge)")
    
    logger.info("Test complete!")

if __name__ == "__main__":
    main()
