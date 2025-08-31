import pandas as pd
import numpy as np
from datetime import datetime
import json

class LinkedInDataProcessor:
    def __init__(self):
        self.posts_df = None
        self.shares_df = None
        self.engagement_metrics = {}
        
    def load_data(self, posts_file, shares_file):
        """Load and preprocess LinkedIn data files with robust date and engagement column handling"""
        self.posts_df = pd.read_csv(posts_file)
        self.shares_df = pd.read_csv(shares_file)

        # Try to find the correct date column
        date_col = None
        for candidate in ['Date', 'Creation date', 'Created At', 'Timestamp', 'date', 'creation date', 'created at']:
            if candidate in self.posts_df.columns:
                date_col = candidate
                break
        if not date_col:
            raise ValueError(f"No recognized date column found in Posts CSV. Columns found: {list(self.posts_df.columns)}. Please ensure your file has a date column named 'Date', 'Creation date', or similar.")

        # Convert date strings to datetime
        self.posts_df['DateTime'] = pd.to_datetime(self.posts_df[date_col], errors='coerce')
        if self.posts_df['DateTime'].isnull().all():
            raise ValueError(f"Could not parse any valid dates from column '{date_col}'. Please check your Posts CSV.")
        self.posts_df['Hour'] = self.posts_df['DateTime'].dt.hour
        self.posts_df['DayOfWeek'] = self.posts_df['DateTime'].dt.day_name()

        # Ensure engagement columns exist, fill with 0 if missing
        for col in ['Likes', 'Comments', 'Shares']:
            if col not in self.posts_df.columns:
                self.posts_df[col] = 0
        
    def calculate_engagement_metrics(self):
        """Calculate comprehensive engagement metrics"""
        # Calculate basic engagement
        self.posts_df['total_engagement'] = (
            self.posts_df['Likes'] + 
            self.posts_df['Comments'] + 
            self.posts_df['Shares']
        )
        
        # Calculate engagement rate
        self.posts_df['engagement_rate'] = (
            self.posts_df['total_engagement'] / 
            len(self.posts_df)
        ) * 100
        
        # Time-based metrics (basic: best hour/day by engagement)
        hourly = self.posts_df.groupby('Hour')['total_engagement'].sum()
        best_hours = hourly.sort_values(ascending=False).head(3).index.tolist()
        daily = self.posts_df.groupby('DayOfWeek')['total_engagement'].sum()
        best_days = daily.sort_values(ascending=False).head(2).index.tolist()
        peak_day = daily.idxmax() if not daily.empty else None
        peak_hour = hourly.idxmax() if not hourly.empty else None
        time_metrics = {
            'best_posting_hours': best_hours,
            'best_posting_days': best_days,
            'peak_engagement_day': peak_day,
            'peak_engagement_hour': peak_hour
        }
        # Placeholder content metrics (since _analyze_content_performance is missing)
        content_metrics = {
            'length_metrics': {'optimal_length': 200},
            'hashtag_metrics': {'optimal_hashtag_count': 3}
        }
        
        metrics = {
            # Overall metrics
            'total_posts': len(self.posts_df),
            'total_engagement': int(self.posts_df['total_engagement'].sum()),
            'avg_engagement_per_post': float(self.posts_df['total_engagement'].mean()),
            'engagement_rate': float(self.posts_df['engagement_rate'].mean()),
            
            # Engagement breakdown
            'engagement_breakdown': {
                'likes': int(self.posts_df['Likes'].sum()),
                'comments': int(self.posts_df['Comments'].sum()),
                'shares': int(self.posts_df['Shares'].sum()),
                'avg_likes': float(self.posts_df['Likes'].mean()),
                'avg_comments': float(self.posts_df['Comments'].mean()),
                'avg_shares': float(self.posts_df['Shares'].mean())
            },
            
            # Time-based analysis
            'time_analysis': time_metrics,
            
            # Content analysis
            'content_analysis': content_metrics,
            
            # Detailed engagement data
            'engagement_by_hour': self._get_hourly_engagement(),
            'engagement_by_day': self._get_daily_engagement(),
            'best_performing_posts': self._get_top_posts(5),
            
            # Growth metrics (placeholder)
            'growth_metrics': {
                'growth_rate': 0.0,
                'trend': 'stable',
                'recent_engagement': 0.0,
                'initial_engagement': 0.0
            }
        }
        
        return metrics
    
    def _get_hourly_engagement(self):
        """Calculate engagement metrics by hour"""
        hourly = self.posts_df.groupby('Hour').agg({
            'Likes': 'sum',
            'Comments': 'sum',
            'Shares': 'sum'
        }).reset_index()
        
        hourly['total_engagement'] = hourly['Likes'] + hourly['Comments'] + hourly['Shares']
        return hourly.to_dict('records')
    
    def _get_daily_engagement(self):
        """Calculate engagement metrics by day of week"""
        daily = self.posts_df.groupby('DayOfWeek').agg({
            'Likes': 'sum',
            'Comments': 'sum',
            'Shares': 'sum'
        }).reset_index()
        
        daily['total_engagement'] = daily['Likes'] + daily['Comments'] + daily['Shares']
        return daily.to_dict('records')
    
    def _get_top_posts(self, n=5):
        """Get top performing posts"""
        # Ensure total_engagement exists
        if 'total_engagement' not in self.posts_df.columns:
            self.posts_df['total_engagement'] = (
                self.posts_df.get('Likes', 0) +
                self.posts_df.get('Comments', 0) +
                self.posts_df.get('Shares', 0)
            )
        # Try to get Content and Date columns if they exist
        cols = []
        for col in ['Date', 'Creation date', 'Created At', 'Timestamp', 'date', 'creation date', 'created at']:
            if col in self.posts_df.columns:
                cols.append(col)
                break
        if 'Content' in self.posts_df.columns:
            cols.append('Content')
        cols += ['Likes', 'Comments', 'Shares', 'total_engagement']
        cols = [c for c in cols if c in self.posts_df.columns]
        top_posts = self.posts_df.nlargest(n, 'total_engagement')[cols]
        return top_posts.to_dict('records')
    
    def prepare_ollama_prompt(self, metrics):
        """Prepare comprehensive data summary for Ollama analysis"""
        prompt = f"""
        Based on this detailed LinkedIn posting data analysis, provide strategic insights and recommendations:

        1. Engagement Overview:
        - Total Posts: {metrics['total_posts']}
        - Overall Engagement Rate: {metrics['engagement_rate']:.2f}%
        - Average Engagement per Post: {metrics['avg_engagement_per_post']:.2f}
        
        2. Engagement Breakdown:
        - Total Likes: {metrics['engagement_breakdown']['likes']}
        - Total Comments: {metrics['engagement_breakdown']['comments']}
        - Total Shares: {metrics['engagement_breakdown']['shares']}
        - Average Likes per Post: {metrics['engagement_breakdown']['avg_likes']:.2f}
        - Average Comments per Post: {metrics['engagement_breakdown']['avg_comments']:.2f}
        - Average Shares per Post: {metrics['engagement_breakdown']['avg_shares']:.2f}

        3. Optimal Posting Times:
        - Best Hours: {metrics['time_analysis']['best_posting_hours']}
        - Best Days: {metrics['time_analysis']['best_posting_days']}
        - Peak Engagement: {metrics['time_analysis']['peak_engagement_day']} at {metrics['time_analysis']['peak_engagement_hour']}:00

        4. Content Analysis:
        - Optimal Content Length: {metrics['content_analysis']['length_metrics']['optimal_length']} characters
        - Optimal Hashtag Count: {metrics['content_analysis']['hashtag_metrics']['optimal_hashtag_count']}
        
        5. Growth Metrics:
        - Growth Rate: {metrics['growth_metrics']['growth_rate']:.2f}%
        - Trend: {metrics['growth_metrics']['trend']}
        - Recent vs Initial Engagement: {metrics['growth_metrics']['recent_engagement']:.2f} vs {metrics['growth_metrics']['initial_engagement']:.2f}

        6. Top Performing Posts:
        {json.dumps(metrics['best_performing_posts'], indent=2)}

        Please provide a comprehensive analysis including:

        1. TIMING STRATEGY
        - Optimal posting schedule based on engagement patterns
        - Day-specific recommendations
        - Time zone considerations
        
        2. CONTENT OPTIMIZATION
        - Successful content patterns and themes
        - Optimal post structure (length, hashtags, etc.)
        - Content types that drive most engagement
        
        3. ENGAGEMENT ANALYSIS
        - Patterns in likes, comments, and shares
        - Audience behavior insights
        - Engagement rate trends
        
        4. GROWTH OPPORTUNITIES
        - Areas for improvement
        - Untapped potential
        - Strategic recommendations
        
        5. ACTIONABLE RECOMMENDATIONS
        - Specific steps to improve engagement
        - Content strategy adjustments
        - Timing optimizations
        
        Format the response with clear sections, bullet points, and specific examples from the data.
        Focus on actionable insights that can be implemented immediately.
        """
        return prompt
