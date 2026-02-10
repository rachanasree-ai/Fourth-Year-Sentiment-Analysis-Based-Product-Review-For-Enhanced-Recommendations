import pandas as pd
from sklearn.preprocessing import MinMaxScaler

def rank_sellers(listings: list):
    """
    listings: List of dicts containing seller info and metrics.
    Returns: List of dicts sorted by trust score.
    """
    if not listings:
        return []

    df = pd.DataFrame(listings)
    
    # Normalize Price (Lower is Better)
    scaler = MinMaxScaler()
    
    # Handle single item case or zero variance
    if len(df) > 1 and df['price_value'].max() != df['price_value'].min():
         df['norm_price'] = 1 - scaler.fit_transform(df[['price_value']])
    else:
        df['norm_price'] = 1.0

    # Normalize Ratings if needed (Assuming they are already 0-5 or similar, but let's normalize to 0-1)
    # If ratings are 1-5, we can just divide by 5 or use scaler
    if len(df) > 1 and df['ratings'].max() != df['ratings'].min():
        df['norm_rating'] = scaler.fit_transform(df[['ratings']])
    else:
        df['norm_rating'] = df['ratings'] / 5.0 

    # Trust Score Calculation
    # Weights: Sentiment(40%), Price(30%), Shipping(20%), Service(10%)
    # Ensure all inputs are float
    df['trust_score'] = (
        (df['llm_sentiment_score'] * 0.4) + 
        (df['norm_price'] * 0.3) + 
        (df['shipping_speed_rating'] * 0.2) + 
        (df['customer_service_rating'] * 0.1)
    )
    
    df = df.sort_values(by='trust_score', ascending=False)
    
    return df.to_dict(orient='records')
