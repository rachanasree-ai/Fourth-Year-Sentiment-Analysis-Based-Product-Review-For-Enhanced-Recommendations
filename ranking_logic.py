
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

def apply_ranking_logic(df):
    # If the data is empty, return it as is
    if df.empty:
        return df

    # Initialize the Scaler for 0-1 Normalization
    scaler = MinMaxScaler()
    
    # 1. Normalize Price (Lower is Better)
    # 1.0 = Cheapest, 0.0 = Most Expensive
    df['norm_price'] = 1 - scaler.fit_transform(df[['price_value']])
    
    # 2. Normalize Star Ratings (Higher is Better)
    df['norm_rating'] = scaler.fit_transform(df[['ratings']])
    
    # 3. Sophisticated Weighted Trust Score Calculation
    # We combine 4 factors: Sentiment, Price, Shipping, and Service
    df['trust_score'] = (
        (df['llm_sentiment_score'] * 0.4) +   # AI Analysis Weight
        (df['norm_price'] * 0.3) +            # Affordability Weight
        (df['shipping_speed_rating'] * 0.2) + # Reliability Weight
        (df['customer_service_rating'] * 0.1) # Support Weight
    )
    
    # 4. Final Ranking
    # Rank sellers for the specific product selected
    df['rank'] = df['trust_score'].rank(ascending=False, method='dense').astype(int)
    
    return df.sort_values(by='rank')