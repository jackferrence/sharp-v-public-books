# Railway Deployment Guide

## Quick Start

1. **Push to GitHub**: Commit and push your code to a GitHub repository
2. **Connect to Railway**: 
   - Go to [railway.app](https://railway.app)
   - Sign up/login with GitHub
   - Click "New Project" → "Deploy from GitHub repo"
   - Select your repository
3. **Configure Environment Variables**:
   - Go to your project settings
   - Add environment variables:
     - `ODDS_API_KEY`: Your TheOddsAPI key (optional)
     - `PORT`: 5000 (Railway will set this automatically)
4. **Deploy**: Railway will automatically deploy your app

## Environment Variables

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| `ODDS_API_KEY` | TheOddsAPI key for backup data | No | - |
| `PORT` | Port for the web server | No | 5000 |
| `RAILWAY_DOMAIN` | Your Railway domain | No | Auto-detected |

## Railway Configuration Files

The project includes these Railway-specific files:

- `railway.json`: Railway deployment configuration
- `Procfile`: Process definition for Railway
- `nixpacks.toml`: Build configuration with Chrome dependencies

## Accessing Your App

Once deployed, Railway will provide you with a URL like:
`https://your-project-name.railway.app`

## Monitoring

- **Logs**: View real-time logs in Railway dashboard
- **Metrics**: Monitor CPU, memory, and network usage
- **Health Checks**: Railway automatically monitors your app health

## Troubleshooting

### Common Issues

1. **Build Failures**:
   - Check that all dependencies are in `requirements.txt`
   - Verify `nixpacks.toml` includes Chrome dependencies

2. **Runtime Errors**:
   - Check Railway logs for detailed error messages
   - Ensure environment variables are set correctly

3. **Scraping Issues**:
   - Sportsbooks may block automated requests
   - Check if IP is blocked or if site structure changed

### Scaling

Railway automatically scales based on traffic. For high-volume scraping:
- Consider upgrading to a paid plan
- Implement request queuing
- Add more sophisticated error handling

## Security Notes

- Never commit API keys to your repository
- Use Railway's environment variables for sensitive data
- Consider implementing rate limiting for production use

## Cost Optimization

- Railway offers a free tier with limited resources
- Monitor usage in the dashboard
- Consider upgrading only if needed for production
