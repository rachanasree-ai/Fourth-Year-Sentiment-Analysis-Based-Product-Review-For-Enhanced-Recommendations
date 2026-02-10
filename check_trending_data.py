import pandas as pd

try:
    df = pd.read_csv("data/amazon_reviews.csv")
    trending = ["iPhone 15 Pro", "Samsung Galaxy S24 Ultra", "Sony WH-1000XM5", "Nike Air Jordan"]
    
    print(f"Total rows in CSV: {len(df)}")
    print(f"Columns: {df.columns.tolist()}")
    
    for t in trending:
        print(f"\nSearching for: {t}")
        matches = df[df['product_name'].str.contains(t, case=False, na=False)]
        if matches.empty:
            print(f"  No matches found for {t}")
        else:
            print(f"  Found {len(matches)} matches.")
            # Print the first few matches with relevant columns
            cols_to_print = ['product_name', 'platform', 'asin', 'flipkart_pid', 'trust_score', 'price_value']
            # Only print columns that exist
            cols_to_print = [c for c in cols_to_print if c in df.columns]
            print(matches[cols_to_print].head(3).to_string())
except Exception as e:
    print(f"Error reading CSV: {e}")
