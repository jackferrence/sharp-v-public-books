import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
ODDS_API_KEY = os.getenv('ODDS_API_KEY', '')

# Sportsbook URLs
PINNACLE_URL = "https://www.pinnacle.com/en/football/nfl/matchups"
DRAFTKINGS_URL = "https://sportsbook.draftkings.com/leagues/football/88670561"
CIRCA_URL = "https://www.circasports.com/sportsbook/football/nfl"
FANDUEL_URL = "https://sportsbook.fanduel.com/sports/navigation/1105.1/10107.3"

# Scraping Configuration
SCRAPE_INTERVAL_MINUTES = 5
REQUEST_TIMEOUT = 30
MAX_RETRIES = 3

# Railway Configuration
RAILWAY_DOMAIN = os.getenv('RAILWAY_DOMAIN', 'localhost:5000')
