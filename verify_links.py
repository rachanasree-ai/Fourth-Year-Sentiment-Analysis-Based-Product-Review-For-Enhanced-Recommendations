
import urllib.parse
import re

def get_platform_link(platform, query, asin=None, flipkart_pid=None):
    # Search Optimization: Preserving specificity for better matching
    cleaned_query = query
    # 1. Replace grouping characters with spaces
    for char in ['(', ')', '-', '[', ']', ',']:
        cleaned_query = cleaned_query.replace(char, ' ')
    # 2. Collapse multiple spaces and trim
    cleaned_query = re.sub(r'\s+', ' ', cleaned_query).strip()
    
    # IMPROVED SEARCH QUERY: Add "buy online" to context if generic
    if not asin and not flipkart_pid:
        # cleaned_query += " buy online" # Optional: add context
        pass
    
    q_encoded_clean = urllib.parse.quote_plus(cleaned_query)
    
    if platform == "Amazon":
        is_valid_asin = False
        if asin and str(asin).lower().strip() not in ['nan', 'none', '']:
             is_valid_asin = True  
        return f"https://www.amazon.in/dp/{asin}" if is_valid_asin else f"https://www.amazon.in/s?k={q_encoded_clean}"
        
    elif platform == "Flipkart":
        if flipkart_pid and str(flipkart_pid).lower().strip() not in ['nan', 'none', '']:
             return f"https://www.flipkart.com/product/p/itme?pid={flipkart_pid}"
        return f"https://www.flipkart.com/search?q={q_encoded_clean}"
    elif platform == "Instamart":
        return f"https://www.swiggy.com/instamart/search?custom_search_key={q_encoded_clean}"
    elif platform == "Blinkit":
        return f"https://blinkit.com/s/?q={q_encoded_clean}"
    elif platform == "Bigbasket":
        return f"https://www.bigbasket.com/ps/?q={q_encoded_clean}"
    elif platform == "Zepto":
        return f"https://www.zeptonow.com/search?query={q_encoded_clean}"
    elif platform == "Myntra":
         return f"https://www.myntra.com/{q_encoded_clean}" 
    elif platform == "Ajio":
         return f"https://www.ajio.com/search/?text={q_encoded_clean}"
    elif platform == "Nykaa":
         return f"https://www.nykaa.com/search/result/?q={q_encoded_clean}"
    elif platform == "Croma":
         return f"https://www.croma.com/search/?q={q_encoded_clean}&text={q_encoded_clean}"
    elif platform == "Reliance Digital":
         return f"https://www.reliancedigital.in/search?q={q_encoded_clean}"
    elif platform == "Pepperfry":
         return f"https://www.pepperfry.com/site_product/search?q={q_encoded_clean}"
    return "#"

# Test Cases
products = [
    {"name": "Nike Air Jordan", "platform": "Myntra"},
    {"name": "Nike Air Jordan", "platform": "Ajio"},
    {"name": "Maybelline Lipstick", "platform": "Nykaa"},
    {"name": "Samsung Galaxy S24", "platform": "Croma"},
    {"name": "Sony Headphones", "platform": "Reliance Digital"},
    {"name": "Office Chair", "platform": "Pepperfry"},
    {"name": "Maggi Noodles", "platform": "Blinkit"},
    {"name": "Coke", "platform": "Zepto"},
    {"name": "iPhone 15", "platform": "Amazon", "asin": "B0CHX1W1XY"},
    {"name": "MacBook Air", "platform": "Flipkart", "pid": "COMGFB2GMTWYR9RB"},
]

print("--- Link Verification ---")
for p in products:
    link = get_platform_link(p["platform"], p["name"], asin=p.get("asin"), flipkart_pid=p.get("pid"))
    print(f"Platform: {p['platform']:<15} | Product: {p['name']:<20} | Link: {link}")
