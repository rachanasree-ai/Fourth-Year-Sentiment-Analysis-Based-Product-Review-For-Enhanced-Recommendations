import pandas as pd

def verify():
    try:
        df = pd.read_csv("data/amazon_reviews.csv")
        print("Data loaded successfully.")
    except Exception as e:
        print(f"Error loading data: {e}")
        return

    trending = ["iPhone 15 Pro", "Samsung Galaxy S24 Ultra", "Sony WH-1000XM5", "Nike Air Jordan"]
    
    print("\nVerifying Trending Products:")
    all_found = True
    for t in trending:
        matches = df[df['product_name'].str.contains(t, case=False, na=False)]
        if not matches.empty:
            matches['trust_score'] = matches['llm_sentiment_score']
            best_match = matches.sort_values(by="trust_score", ascending=False).iloc[0]
            print(f"[OK] Found '{t}': {best_match['product_name']} - Score: {best_match['trust_score']:.2f}")
        else:
            print(f"[FAIL] Could not find listing for '{t}'")
            all_found = False
            
    if all_found:
        print("\nSUCCESS: All trending products have matching data.")
    else:
        print("\nWARNING: Some trending products are missing data.")

if __name__ == "__main__":
    verify()
