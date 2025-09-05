# Sharp vs Retail Odds Comparison Tool

A web scraper that compares odds between sharp sportsbooks (Pinnacle) and retail sportsbooks (DraftKings, Circa, FanDuel) to identify arbitrage opportunities and value bets.

## Features

- **Real-time Odds Scraping**: Automatically scrapes odds from multiple sportsbooks
- **Sharp vs Retail Comparison**: Compares Pinnacle (sharp book) against retail books
- **Arbitrage Detection**: Identifies arbitrage opportunities with significant edges
- **Web Interface**: Clean, responsive dashboard to view comparisons
- **Railway Deployment**: Runs on Railway to bypass network restrictions

## Sportsbooks Supported

- **Sharp Book**: Pinnacle Sports
- **Retail Books**: DraftKings, Circa Sports, FanDuel

## Setup

### Local Development

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file with your API keys:
   ```
   ODDS_API_KEY=your_odds_api_key_here
   RAILWAY_DOMAIN=localhost:5000
   ```
4. Run the application:
   ```bash
   python app.py
   ```
5. Open your browser to `http://localhost:5000`

### Railway Deployment

1. Connect your GitHub repository to Railway
2. Set environment variables in Railway dashboard:
   - `ODDS_API_KEY`: Your TheOddsAPI key (optional)
   - `RAILWAY_DOMAIN`: Your Railway domain
3. Deploy automatically

## How It Works

1. **Scraping**: Uses Selenium WebDriver to scrape odds from each sportsbook
2. **Comparison**: Compares odds between Pinnacle and retail books
3. **Edge Calculation**: Calculates the edge for each side of a bet
4. **Arbitrage Detection**: Identifies opportunities with >5% edge
5. **Web Display**: Shows results in an easy-to-read dashboard

## API Endpoints

- `GET /` - Main dashboard
- `GET /api/comparisons` - Raw odds comparisons data
- `GET /api/arbitrage` - Arbitrage opportunities
- `GET /api/stats` - Summary statistics
- `GET /api/refresh` - Manually refresh odds data

## Configuration

Edit `config.py` to modify:
- Scraping intervals
- Request timeouts
- Sportsbook URLs
- Edge thresholds

## Important Notes

- **Legal Compliance**: Ensure you comply with local gambling laws
- **Rate Limiting**: Respects sportsbook rate limits
- **Network Access**: Designed to run on Railway to bypass school/work restrictions
- **Data Accuracy**: Always verify odds before placing bets

## Troubleshooting

### Common Issues

1. **ChromeDriver Issues**: The app automatically downloads ChromeDriver
2. **Network Timeouts**: Increase timeout values in config.py
3. **Scraping Failures**: Sportsbooks may change their HTML structure

### Logs

Check Railway logs for detailed error information.

## Disclaimer

This tool is for educational purposes only. Always verify odds independently before placing any bets. The authors are not responsible for any financial losses.
