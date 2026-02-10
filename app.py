import streamlit as st
import pandas as pd
import requests
import time
from backend.ranking_logic_backend import rank_sellers
import random
import urllib.parse
import re

# Set page config
st.set_page_config(page_title="Best Buy", layout="wide", page_icon="🛍️")

# --- Styling & CSS (Vibrant Background & Modern UI) ---
st.markdown("""
<style>
    /* Global Styles */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Background & Container */
    .stApp {
        background: linear-gradient(135deg, #000000 0%, #0f172a 40%, #1e3a8a 100%);
        background-attachment: fixed;
    }
    
    /* Typography Overrides (White text for dark bg) */
    h1, h2, h3, h4, h5, h6, .stMarkdown, p, span, div {
        color: #f8fafc;
    }

    /* Dropdown text fix - Aggressive Overrides */
    .stSelectbox div[data-baseweb="select"] > div {
        color: black !important;
        -webkit-text-fill-color: black !important;
    }
    
    /* Target the dropdown menu items specifically */
    div[role="listbox"] li, 
    div[role="listbox"] div, 
    div[role="listbox"] span {
        color: #000000 !important;
        background-color: #ffffff !important;
    }
    
    /* Target popover content generally */
    div[data-baseweb="popover"] {
        background-color: white !important;
    }
    div[data-baseweb="popover"] div, 
    div[data-baseweb="popover"] li, 
    div[data-baseweb="popover"] span {
        color: black !important;
    }

    /* Input Placeholder Text */
    ::placeholder {
        color: #333333 !important;
        opacity: 1; /* Firefox */
    }
    
    /* Input Fields */
    .stTextInput > div > div > input {
        background: linear-gradient(90deg, #e0e7ff 0%, #f3e8ff 100%) !important;
        border: 1px solid rgba(255, 255, 255, 0.4);
        color: #000000 !important;
        font-weight: 600;
        border-radius: 12px;
        padding: 12px 16px;
    }
    .stTextInput > div > div > input:focus {
        border-color: #6366f1;
        box-shadow: 0 0 0 2px rgba(99, 102, 241, 0.4);
    }
    
    /* Select Box */
    .stSelectbox > div > div > div {
        background: linear-gradient(90deg, #e0e7ff 0%, #f3e8ff 100%) !important;
        color: #000000 !important;
        border: 1px solid rgba(255, 255, 255, 0.4);
        border-radius: 12px;
    }
    
    /* SVG Icon color in Selectbox */
    .stSelectbox svg {
        fill: #000000 !important;
    }
    
    /* Dropdown Menu Options */
    div[role="listbox"] ul {
        background-color: #ffffff !important;
        color: black !important;
    }
    
    /* Cards & Containers */
    .card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 24px;
        transition: transform 0.2s ease;
    }
    
    /* Ensure text inside white cards matches light theme readability */
    .card h1, .card h2, .card h3, .card h4, .card p, .card span, .card div, .card b, .card strong {
        color: #1e293b !important;
    }
    
    /* Product Grid Card */
    .product-card {
        background: white;
        border-radius: 16px;
        padding: 16px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
        transition: all 0.3s ease;
        border: 1px solid #e2e8f0;
        height: 100%;
        display: flex;
        flex-direction: column;
    }
    .product-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 20px rgba(0, 0, 0, 0.1);
        border-color: #6366f1;
    }
    
    .product-card h3, .product-card div, .product-card span, .product-card p {
        color: #1e293b !important;
    }

    /* Buttons */
    .buy-button {
        background: linear-gradient(135deg, #4f46e5 0%, #4338ca 100%);
        color: white !important;
        padding: 12px;
        border-radius: 8px;
        text-align: center;
        width: 100%;
        font-weight: 600;
        text-decoration: none;
        display: block;
        margin-top: auto;
        transition: opacity 0.2s;
        box-shadow: 0 4px 6px rgba(79, 70, 229, 0.3);
    }
    .buy-button:hover {
        opacity: 0.9;
        box-shadow: 0 6px 12px rgba(79, 70, 229, 0.4);
    }
    
    /* Trust Badges */
    .trust-badge {
        font-size: 0.75rem;
        font-weight: 700;
        padding: 4px 8px;
        border-radius: 6px;
        text-transform: uppercase;
    }
    
    /* Platform Tags */
    .platform-tag {
        font-size: 0.75rem;
        font-weight: 600;
        padding: 4px 8px;
        border-radius: 6px;
        display: inline-block;
    }
    
    /* Coupon Styling */
    .coupon-card {
        background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
        position: relative;
        padding: 16px;
        border-radius: 12px;
        color: white;
        margin-bottom: 16px;
        border: 1px dashed rgba(255,255,255,0.4);
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .coupon-card div, .coupon-card span {
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

# --- Helper Functions ---
# --- Constants ---
CATEGORY_IMAGES = {
    "Smartphones": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800&auto=format&fit=crop",
    "Laptops": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?q=80&w=800&auto=format&fit=crop",
    "Headphones": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?q=80&w=800&auto=format&fit=crop",
    "Shoes": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?q=80&w=800&auto=format&fit=crop",
    "Watches": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?q=80&w=800&auto=format&fit=crop",
    "Books": "https://images.unsplash.com/photo-1495446815901-a7297e633e8d?q=80&w=800&auto=format&fit=crop",
    "Handbags": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?q=80&w=800&auto=format&fit=crop",
    "Kitchen": "https://images.unsplash.com/photo-1556910103-1c02745a30bf?q=80&w=800&auto=format&fit=crop",
    "Grocery": "https://images.unsplash.com/photo-1542838132-92c53300491e?q=80&w=800&auto=format&fit=crop",
    "Personal Care": "https://images.unsplash.com/photo-1556228578-857e1026e632?q=80&w=800&auto=format&fit=crop",
    "Household": "https://images.unsplash.com/photo-1563453392212-326f5e854473?q=80&w=800&auto=format&fit=crop"
}

def get_platform_style(platform):
    styles = {
        "Amazon": {"color": "#EA580C", "bg": "#fff7ed", "border": "#ffedd5"},
        "Flipkart": {"color": "#2563EB", "bg": "#eff6ff", "border": "#dbeafe"},
        "Instamart": {"color": "#F97316", "bg": "#fff7ed", "border": "#ffedd5"},
        "Blinkit": {"color": "#ca8a04", "bg": "#fefce8", "border": "#fef9c3"},
        "Bigbasket": {"color": "#65A30D", "bg": "#ecfccb", "border": "#d9f99d"},
        "Zepto": {"color": "#9333EA", "bg": "#f3e8ff", "border": "#e9d5ff"}
    }
    return styles.get(platform, {"color": "#4b5563", "bg": "#f3f4f6", "border": "#e5e7eb"})

def get_platform_link(platform, query, asin=None, flipkart_pid=None):
    cleaned_query = query
    for char in ['(', ')', '-', '[', ']', ',']:
        cleaned_query = cleaned_query.replace(char, ' ')
    
    cleaned_query = re.sub(r'\s+', ' ', cleaned_query).strip()
    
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
         return f"https://www.myntra.com/{cleaned_query.replace(' ', '-')}" if " " not in cleaned_query else f"https://www.myntra.com/search?text={q_encoded_plus}"
    
    elif platform == "Ajio":
         return f"https://www.ajio.com/search/?text={q_encoded_plus}"
    
    elif platform == "Nykaa":
         return f"https://www.nykaa.com/search/result/?q={q_encoded_plus}"
    
    elif platform == "Croma":
         return f"https://www.croma.com/search/?q={q_encoded_plus}&text={q_encoded_plus}"
    
    elif platform == "Reliance Digital":
         return f"https://www.reliancedigital.in/search?q={q_encoded_plus}"
    
    elif platform == "Pepperfry":
         return f"https://www.pepperfry.com/site_product/search?q={q_encoded_plus}"
         
    return f"https://www.google.com/search?q={q_encoded_plus}+on+{platform}"

def get_verdict(score):
    if score >= 90: return "🏆 Highly Recommended"
    if score >= 80: return "✅ Excellent Buy"
    if score >= 70: return "👍 Good Deal"
    if score >= 50: return "⚠️ Fair"
    return "❌ Avoid"

# --- Main Application ---
def main():
    # --- Header Section ---
    st.markdown("""
        <div style="text-align: center; margin-bottom: 40px; padding: 20px 0;">
            <h1 style="font-size: 3.5rem; font-weight: 800; background: linear-gradient(to right, #818cf8, #c084fc); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 10px;">
                BEST BUY
            </h1>
            <p style="font-size: 1.2rem; color: #cbd5e1; font-weight: 300; letter-spacing: 0.5px;">
                Compare Prices. Check Trust. Buy Smart.
            </p>
        </div>
    """, unsafe_allow_html=True)

    # --- Search Section ---
    try:
        df = pd.read_csv("data/amazon_reviews.csv")
    except Exception as e:
        st.error("Data not found. Please regenerate data.")
        return

    all_products = sorted(df['product_name'].unique().tolist())
    
    col_search_1, col_search_2 = st.columns([1, 6])
    with col_search_2:
        selected_product = st.selectbox(
            "Product Search", 
            options=all_products,
            index=None,
            placeholder="🔍   Search for products (e.g. iPhone 15, Samsung TV...)",
            label_visibility="collapsed"
        )
    with col_search_1:
         st.markdown(f'<div style="font-size: 1.2em; padding-top: 10px; font-weight: bold; color:white;">Find Best Deal:</div>', unsafe_allow_html=True)


    # --- Main Content ---
    if selected_product:
        product_listings = df[df['product_name'] == selected_product].to_dict(orient='records')
        ranked_listings = rank_sellers(product_listings)
        
        if ranked_listings:
            best = ranked_listings[0]
                
            # --- HERO SECTION: Best Option ---
            st.markdown(f"### 🏆 Top Choice: {selected_product}")
            
            # Prepare data for HTML
            img_url = best.get('image_url')
            if not img_url or pd.isna(img_url):
                img_url = CATEGORY_IMAGES.get(best.get('category'), "https://placehold.co/400x400?text=No+Image")
            
            score = int(best['trust_score'] * 100)
            score_color = "#16a34a" if score >= 80 else "#ca8a04" if score >= 60 else "#dc2626"
            verdict = get_verdict(score)
            p_style = get_platform_style(best['platform'])
            link = get_platform_link(best['platform'], selected_product, best.get('asin'), best.get('flipkart_pid'))
            
            # --- HERO SECTION: Best Option (Native Streamlit) ---
            with st.container(border=True):
                col1, col2 = st.columns([1, 2])
                
                with col1:
                    st.image(img_url, use_container_width=True)
                
                with col2:
                    st.markdown(f"### {best['platform']}")
                    st.caption(f"Sold by {best['seller_name']}")
                    
                    st.markdown(f"**Trust Score:** :green[{score}/100]" if score >= 80 else f"**Trust Score:** :orange[{score}/100]" if score >= 60 else f"**Trust Score:** :red[{score}/100]")
                    st.markdown(f"**Verdict:** {verdict}")
                    
                    st.link_button(f"BUY NOW ON {best['platform'].upper()}", link, type="primary", use_container_width=True)
                    
                    if "search" in link or "s?k=" in link:
                         st.caption("*Link redirects to search results")

            # --- Comparison Table ---
            st.subheader("📊 Price & Trust Comparison")
            comp_data = []
            for item in ranked_listings:
                i_score = int(item['trust_score'] * 100)
                comp_data.append({
                    "Platform": item['platform'],
                    "Seller": item['seller_name'],
                    # "Price": f"₹{item['price_value']:,}", # Removed as per user request
                    "Trust Score": f"{i_score}/100",
                    "Verdict": get_verdict(i_score)
                })
            
            # Custom Styling for DataFrame
            st.dataframe(
                pd.DataFrame(comp_data), 
                width='stretch', 
                hide_index=True,
                column_config={
                    "Trust Score": st.column_config.ProgressColumn(
                        "Trust Score",
                        format="%f",
                        min_value=0,
                        max_value=100,
                    )
                }
            )
            
            # --- All Options Grid ---
            st.markdown("<br>", unsafe_allow_html=True)
            st.subheader("Other Options")
                
            grid_cols = st.columns(3)
            for i, item in enumerate(ranked_listings[1:]): # Skip first as it is hero
                with grid_cols[i % 3]:
                    p_style = get_platform_style(item['platform'])
                    i_score = int(item['trust_score'] * 100)
                    i_link = get_platform_link(item['platform'], selected_product, item.get('asin'), item.get('flipkart_pid'))
                    i_verdict = get_verdict(i_score)
                    
                    st.markdown(f"""
                    <div class="product-card">
                        <div style="display: flex; justify-content: space-between; margin-bottom: 12px;">
                            <span class="platform-tag" style="background: {p_style['bg']}; color: {p_style['color']}; border: 1px solid {p_style['border']}">{item['platform']}</span>
                            <!-- Trust Score removed from header, moving to body -->
                        </div>
                        <div style="font-weight: 600; margin-bottom: 4px; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; color: #1e293b;">{item['seller_name']}</div>
                        <div style="font-size: 1.5em; font-weight: 800; color: {'#16a34a' if i_score>=80 else '#ea580c'}; margin-bottom: 8px;">Trust Score: {i_score}/100</div>
                        <div style="font-size: 0.9em; color: #64748b; font-weight: 500;">{i_verdict}</div>
                        <a href="{i_link}" target="_blank" style="display: block; margin-top: auto; padding-top: 12px; text-align: center; color: #4f46e5; font-weight: 700; text-decoration: none;">View Deal ➔</a>
                    </div>
                    <div style="margin-bottom: 24px;"></div> 
                    """, unsafe_allow_html=True) 

    else:
        # Landing State
        st.info("👋 Type a product name above to start comparing prices across Amazon, Flipkart, Blinkit, & more!")
        
        st.markdown("### 🔥 Trending Now")
        cols = st.columns(4)
        trending = ["iPhone 15 Pro", "Samsung Galaxy S24 Ultra", "Sony WH-1000XM5", "Nike Air Jordan"]
        
        for i, t in enumerate(trending):
            with cols[i]:
                matches = df[df['product_name'].str.contains(t, case=False, na=False)]
                if not matches.empty:
                    ranked_matches = rank_sellers(matches.to_dict(orient='records'))
                    if ranked_matches:
                        best_match = ranked_matches[0]
                        
                        p_style = get_platform_style(best_match['platform'])
                        i_score = int(best_match['trust_score'] * 100)
                        i_link = get_platform_link(best_match['platform'], best_match['product_name'], best_match.get('asin'), best_match.get('flipkart_pid'))
                        i_verdict = get_verdict(i_score)
                        
                        img_url = best_match.get('image_url')
                        if not img_url or pd.isna(img_url):
                            img_url = CATEGORY_IMAGES.get(best_match.get('category'), "https://placehold.co/400x400?text=No+Image")

                        st.markdown(f"""
                        <div class="product-card" style="min-height: 480px;">
                            <div style="height: 200px; overflow: hidden; display: flex; align-items: center; justify-content: center; margin-bottom: 16px; background: #f8fafc; border-radius: 8px;">
                                <img src="{img_url}" style="max-height: 100%; max-width: 100%; object-fit: contain;">
                            </div>
                            <div style="display: flex; justify-content: space-between; margin-bottom: 12px;">
                                <span class="platform-tag" style="background: {p_style['bg']}; color: {p_style['color']}; border: 1px solid {p_style['border']}">{best_match['platform']}</span>
                            </div>
                            <div style="font-weight: 700; margin-bottom: 4px; font-size: 1rem; line-height: 1.4; height: 2.8em; overflow: hidden; color: #1e293b;">{best_match['product_name']}</div>
                            <div style="font-size: 1.5em; font-weight: 800; color: {'#16a34a' if i_score>=80 else '#ea580c'}; margin-bottom: 8px;">Trust Score: {i_score}/100</div>
                            <div style="font-size: 0.9em; color: #64748b; margin-bottom: 16px;">{i_verdict}</div>
                            <a href="{i_link}" target="_blank" class="buy-button">Check Deal</a>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.warning(f"No listings found for {t}")

if __name__ == "__main__":
    main()