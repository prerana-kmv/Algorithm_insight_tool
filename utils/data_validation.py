def validate_csv_format(df, required_columns):
    """Validate CSV file format and columns"""
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {', '.join(missing_columns)}")
    return True

def clean_and_validate_data(df):
    """Clean and validate data types"""
    # Remove any null values
    df = df.dropna(subset=['Date', 'Likes', 'Comments', 'Shares'])
    
    # Convert engagement metrics to integers
    df['Likes'] = df['Likes'].astype(int)
    df['Comments'] = df['Comments'].astype(int)
    df['Shares'] = df['Shares'].astype(int)
    
    # Ensure date format is correct
    df['Date'] = pd.to_datetime(df['Date'])
    
    return df

def format_for_ollama(metrics, posts_data):
    """Format data specifically for Ollama analysis"""
    return {
        "metrics_summary": {
            "total_posts": metrics['total_posts'],
            "total_engagement": metrics['total_engagement'],
            "engagement_rate": f"{metrics['engagement_rate']:.2f}%",
            "avg_engagement": metrics['avg_engagement_per_post'],
        },
        "engagement_patterns": {
            "by_day": metrics['engagement_by_day'],
            "by_hour": metrics['engagement_by_hour'],
            "peak_times": {
                "best_days": metrics['time_analysis']['best_posting_days'],
                "best_hours": metrics['time_analysis']['best_posting_hours']
            }
        },
        "content_insights": {
            "length_metrics": metrics['content_analysis']['length_metrics'],
            "hashtag_metrics": metrics['content_analysis']['hashtag_metrics']
        },
        "top_posts": [
            {
                "date": post['Date'].strftime("%Y-%m-%d %H:%M"),
                "content": post['Content'],
                "total_engagement": post['total_engagement'],
                "likes": post['Likes'],
                "comments": post['Comments'],
                "shares": post['Shares']
            }
            for post in metrics['best_performing_posts']
        ],
        "growth_metrics": metrics['growth_metrics']
    }
