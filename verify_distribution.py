
import pandas as pd

try:
    df = pd.read_csv('data/amazon_reviews.csv')
    
    # Logic to find the winner for each product
    # The app logic is: filter by product name -> max trust score (llm_sentiment_score)
    
    winners = []
    products = df['product_name'].unique()
    
    print(f"Total Products: {len(products)}")
    
    for p in products:
        subset = df[df['product_name'] == p]
        if subset.empty: continue
        
        # Find row with max sentiment score (Trust Score)
        # In case of ties/strict price, the generation logic ensured winner has high trust.
        winner_row = subset.loc[subset['llm_sentiment_score'].idxmax()]
        winners.append(winner_row['platform'])
        
    # Count wins per platform
    win_counts = pd.Series(winners).value_counts()
    
    print("\n--- Platform Win Distribution ---")
    print(win_counts)
    
except Exception as e:
    print(f"Error: {e}")
