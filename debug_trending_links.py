import pandas as pd
import urllib.parse
import re

# Copy of get_platform_link from app.py to ensure identical logic
def get_platform_link(platform, query, asin=None, flipkart_pid=None):
    # Search Optimization: Preserving specificity for better matching
    cleaned_query = query
    # 1. Replace grouping characters with spaces
    for char in ['(', ')', '-', '[', ']', ',']:
        cleaned_query = cleaned_query.replace(char, ' ')
    
    # 2. Collapse multiple spaces and trim
    cleaned_query = re.sub(r'\s+', ' ', cleaned_query).strip()
    
    # 3. Platform Specific Adjustments
    q_encoded = urllib.parse.quote(cleaned_query)
    q_encoded_plus = urllib.parse.quote_plus(cleaned_query)
    
    if platform == "Amazon":
        is_valid_asin = False
        if asin and not pd.isna(asin):
            if str(asin).lower().strip() not in ['nan', 'none', '']:
                is_valid_asin = True
        return f"https://www.amazon.in/dp/{asin}" if is_valid_asin else f"https://www.amazon.in/s?k={q_encoded_plus}"
        
    elif platform == "Flipkart":
        is_valid_pid = False
        if flipkart_pid and not pd.isna(flipkart_pid):
             if str(flipkart_pid).lower().strip() not in ['nan', 'none', '']:
                 is_valid_pid = True
        return f"https://www.flipkart.com/search?q={flipkart_pid}" if is_valid_pid else f"https://www.flipkart.com/search?q={q_encoded_plus}"
    
    elif platform == "Instamart":
        return f"https://www.swiggy.com/instamart/search?custom_search_key={q_encoded_plus}"
    
    elif platform == "Blinkit":
        return f"https://blinkit.com/s/?q={q_encoded_plus}"
    
    elif platform == "Bigbasket":
        return f"https://www.bigbasket.com/ps/?q={q_encoded_plus}"
    
    elif platform == "Zepto":
        return f"https://www.zeptonow.com/search?query={q_encoded_plus}"
    
    elif platform == "Myntra":
         return f"https://www.myntra.com/{cleaned_query.replace(' ', '-')}" if " " not in cleaned_query else f"https://www.myntra.com/myntra-fashion-store?text={q_encoded_plus}"
    
    elif platform == "Ajio":
         return f"https://www.ajio.com/search/?text={q_encoded_plus}"
    
    elif platform == "Nykaa":
         return f"https://www.nykaa.com/search/result/?q={q_encoded_plus}"
    
    elif platform == "Croma":
         # Croma search structure
         return f"https://www.croma.com/search/?q={q_encoded_plus}&text={q_encoded_plus}"
    
    elif platform == "Reliance Digital":
         return f"https://www.reliancedigital.in/search?q={q_encoded_plus}"
    
    elif platform == "Pepperfry":
         return f"https://www.pepperfry.com/site_product/search?q={q_encoded_plus}"
         
    # Fallback to Google Search if platform logic missing
    return f"https://www.google.com/search?q={q_encoded_plus}+on+{platform}"

def debug():
    try:
        df = pd.read_csv("data/amazon_reviews.csv")
        print("Data loaded successfully.")
    except Exception as e:
        print(f"Error loading data: {e}")
        return

    trending = ["iPhone 15 Pro", "Samsung Galaxy S24 Ultra", "Sony WH-1000XM5", "Nike Air Jordan"]
    
    print("\nDebugging Platform Links (Forced):")
    # Force check specific platforms for trending items to see generated URLs
    platforms_to_check = ["Amazon", "Flipkart", "Myntra"]
    
    for t in trending:
        matches = df[df['product_name'].str.contains(t, case=False, na=False)]
        if not matches.empty:
            best_match = matches.iloc[0] # Just take the first match
            product_name = best_match['product_name']
            asin = best_match.get('asin')
            flipkart_pid = best_match.get('flipkart_pid')
            
            print(f"\nItem: {t}")
            print(f"Match: {product_name}")
            
            for p in platforms_to_check:
                link = get_platform_link(p, product_name, asin, flipkart_pid)
                print(f"  {p}: {link}")

if __name__ == "__main__":
    debug()
