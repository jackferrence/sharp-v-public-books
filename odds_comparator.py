import pandas as pd
from typing import Dict, List, Tuple
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class OddsComparator:
    """Compare odds between sharp and retail sportsbooks"""
    
    def __init__(self):
        self.odds_data = []
        self.comparisons = []
    
    def add_odds_data(self, odds_data: List[Dict]):
        """Add odds data from a sportsbook"""
        self.odds_data.extend(odds_data)
    
    def compare_odds(self) -> List[Dict]:
        """Compare odds between Pinnacle and retail books"""
        if not self.odds_data:
            return []
        
        # Convert to DataFrame for easier manipulation
        df = pd.DataFrame(self.odds_data)
        
        # Group by matchup (team1 vs team2)
        comparisons = []
        
        for _, group in df.groupby(['team1', 'team2']):
            pinnacle_odds = group[group['sportsbook'] == 'Pinnacle']
            retail_odds = group[group['sportsbook'].isin(['DraftKings', 'Circa', 'FanDuel'])]
            
            if len(pinnacle_odds) > 0 and len(retail_odds) > 0:
                pinnacle_row = pinnacle_odds.iloc[0]
                
                for _, retail_row in retail_odds.iterrows():
                    comparison = self._create_comparison(pinnacle_row, retail_row)
                    comparisons.append(comparison)
        
        self.comparisons = comparisons
        return comparisons
    
    def _create_comparison(self, pinnacle_row: pd.Series, retail_row: pd.Series) -> Dict:
        """Create a comparison between Pinnacle and retail odds"""
        # Calculate implied probabilities
        pinnacle_prob1 = 1 / pinnacle_row['team1_odds']
        pinnacle_prob2 = 1 / pinnacle_row['team2_odds']
        retail_prob1 = 1 / retail_row['team1_odds']
        retail_prob2 = 1 / retail_row['team2_odds']
        
        # Calculate edge (positive means retail book has edge)
        team1_edge = retail_prob1 - pinnacle_prob1
        team2_edge = retail_prob2 - pinnacle_prob2
        
        # Determine best bet
        best_bet = None
        if team1_edge > 0.02:  # 2% edge threshold
            best_bet = f"{retail_row['team1']} at {retail_row['sportsbook']}"
        elif team2_edge > 0.02:
            best_bet = f"{retail_row['team2']} at {retail_row['sportsbook']}"
        
        return {
            'matchup': f"{pinnacle_row['team1']} vs {pinnacle_row['team2']}",
            'pinnacle_team1_odds': pinnacle_row['team1_odds'],
            'pinnacle_team2_odds': pinnacle_row['team2_odds'],
            'retail_sportsbook': retail_row['sportsbook'],
            'retail_team1_odds': retail_row['team1_odds'],
            'retail_team2_odds': retail_row['team2_odds'],
            'team1_edge': round(team1_edge * 100, 2),  # Convert to percentage
            'team2_edge': round(team2_edge * 100, 2),
            'best_bet': best_bet,
            'timestamp': datetime.now().isoformat()
        }
    
    def get_arbitrage_opportunities(self) -> List[Dict]:
        """Find arbitrage opportunities"""
        arbitrage_ops = []
        
        for comparison in self.comparisons:
            # Check if there's an arbitrage opportunity
            if comparison['team1_edge'] > 0.05 or comparison['team2_edge'] > 0.05:
                arbitrage_ops.append({
                    'matchup': comparison['matchup'],
                    'opportunity': comparison['best_bet'],
                    'edge': max(comparison['team1_edge'], comparison['team2_edge']),
                    'retail_book': comparison['retail_sportsbook']
                })
        
        return arbitrage_ops
    
    def get_summary_stats(self) -> Dict:
        """Get summary statistics"""
        if not self.comparisons:
            return {}
        
        total_comparisons = len(self.comparisons)
        positive_edges = len([c for c in self.comparisons if c['team1_edge'] > 0 or c['team2_edge'] > 0])
        arbitrage_ops = len(self.get_arbitrage_opportunities())
        
        avg_edge = sum(max(c['team1_edge'], c['team2_edge']) for c in self.comparisons) / total_comparisons
        
        return {
            'total_comparisons': total_comparisons,
            'positive_edges': positive_edges,
            'arbitrage_opportunities': arbitrage_ops,
            'average_edge': round(avg_edge, 2),
            'last_updated': datetime.now().isoformat()
        }
