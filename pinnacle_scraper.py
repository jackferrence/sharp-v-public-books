import json
import re
from typing import Dict, List
from .base_scraper import BaseScraper
import logging

logger = logging.getLogger(__name__)

class PinnacleScraper(BaseScraper):
    """Scraper for Pinnacle Sports odds"""
    
    def __init__(self):
        super().__init__("Pinnacle", "https://www.pinnacle.com/en/football/nfl/matchups")
    
    def scrape_odds(self) -> List[Dict]:
        """Scrape NFL odds from Pinnacle"""
        odds_data = []
        
        try:
            # Pinnacle often loads odds via JavaScript, so we'll use Selenium
            driver = self.safe_selenium_scrape(self.url, wait_for_element="[data-testid='matchup-row']")
            
            if not driver:
                logger.error("Failed to load Pinnacle page")
                return odds_data
            
            # Wait for odds to load
            import time
            time.sleep(5)
            
            # Look for matchup elements
            matchup_elements = driver.find_elements("css selector", "[data-testid='matchup-row']")
            
            for element in matchup_elements:
                try:
                    # Extract team names
                    teams = element.find_elements("css selector", "[data-testid='team-name']")
                    if len(teams) >= 2:
                        team1 = teams[0].text.strip()
                        team2 = teams[1].text.strip()
                        
                        # Extract odds
                        odds_elements = element.find_elements("css selector", "[data-testid='odds-button']")
                        if len(odds_elements) >= 2:
                            team1_odds = self._parse_odds(odds_elements[0].text)
                            team2_odds = self._parse_odds(odds_elements[1].text)
                            
                            if team1_odds and team2_odds:
                                odds_data.append({
                                    'sportsbook': 'Pinnacle',
                                    'team1': team1,
                                    'team2': team2,
                                    'team1_odds': team1_odds,
                                    'team2_odds': team2_odds,
                                    'timestamp': self._get_timestamp()
                                })
                                
                except Exception as e:
                    logger.warning(f"Error parsing Pinnacle matchup: {e}")
                    continue
            
            driver.quit()
            
        except Exception as e:
            logger.error(f"Error scraping Pinnacle: {e}")
        
        return odds_data
    
    def _parse_odds(self, odds_text: str) -> float:
        """Parse odds text to decimal format"""
        try:
            # Remove any non-numeric characters except +, -, and decimal point
            cleaned = re.sub(r'[^\d+\-.]', '', odds_text)
            
            if '+' in cleaned:
                # Positive American odds
                value = float(cleaned.replace('+', ''))
                return (value / 100) + 1
            elif '-' in cleaned:
                # Negative American odds
                value = float(cleaned.replace('-', ''))
                return (100 / value) + 1
            else:
                # Assume decimal odds
                return float(cleaned)
        except:
            return None
    
    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().isoformat()
