import pandas as pd
import random
import os
import sys

# Add current directory to path so we can import backend
sys.path.append(os.getcwd())

from backend.sentiment_engine import SentimentAnalyzer

# 1. Ensure the directory exists
if not os.path.exists('data'):
    os.makedirs('data')

# 2. Initialize AI Engine
print("Initializing AI Sentiment Engine... (This may take a minute)")
analyzer = SentimentAnalyzer()

# --- REVIEW POOLS ---
POSITIVE_REVIEWS = [
    "Absolutely love this! The quality is top-notch.",
    "Great value for money. Highly recommended.",
    "Exceeded my expectations. Fast delivery too.",
    "The build quality is premium and feels durable.",
    "Works perfectly as described. A solid purchase.",
    "Five stars! I am very happy with this product.",
    "Customer service was excellent and the item is great.",
    "Best purchase I've made this year. seamless experience.",
    "Authentic product. Verified the serial number.",
    "Packaging was secure and product arrived pristine."
]

NEUTRAL_REVIEWS = [
    "It's okay. Does the job but nothing special.",
    "Decent product for the price, but could be better.",
    "Delivery was a bit late, but the item is fine.",
    "Average quality. You get what you pay for.",
    "Not bad, but I've seen better options.",
    "Instruction manual was confusing, but product works.",
    "Mixed feelings. Some features are good, others lack.",
    "Packaging was damaged but item survived.",
    "It serves the purpose. No major complaints.",
    "A bit slightly overpriced for what it offers."
]

NEGATIVE_REVIEWS = [
    "Terrible experience. The product stopped working after a day.",
    "Waste of money. Do not buy this.",
    "Poor quality material. Feels very cheap.",
    "Seller sent the wrong color. Very frustrated.",
    "Arrived broken. Return process is a nightmare.",
    "Complete scam. Not an original product.",
    "Customer service was rude and unhelpful.",
    "Battery life is awful, barely lasts an hour.",
    "Does not match the description at all.",
    "Regret buying this. Looking for a refund."
]

REAL_PRODUCTS = [
    # --- SMARTPHONES (20) ---
    {"category": "Smartphones", "name": "Apple iPhone 15 Pro (128 GB) - Natural Titanium", "brand": "Apple", "sellers": ["Appario Retail", "Imagine Tresor"], "base_price": 134900, "asin": "B0CHx2F5QT"},
    {"category": "Smartphones", "name": "Apple iPhone 15 (128 GB) - Blue", "brand": "Apple", "sellers": ["Appario Retail", "Croma"], "base_price": 54900, "asin": "B0CHX1W1XY"},
    {"category": "Smartphones", "name": "Apple iPhone 14 (128 GB) - Midnight", "brand": "Apple", "sellers": ["Appario Retail", "Amazon.in"], "base_price": 52999},
    {"category": "Smartphones", "name": "Apple iPhone 13 (128 GB) - Starlight", "brand": "Apple", "sellers": ["Imagine", "Flipkart"], "base_price": 48999},
    {"category": "Smartphones", "name": "Samsung Galaxy S24 Ultra 5G (Titanium Gray)", "brand": "Samsung", "sellers": ["Samsung India", "STPL"], "base_price": 129999, "asin": "B0CS81JVY3", "flipkart_pid": "MOBGY66G9K5F5YGF"},
    {"category": "Smartphones", "name": "Samsung Galaxy S24 Plus 5G (Video)", "brand": "Samsung", "sellers": ["Samsung India", "Electro Saver"], "base_price": 99999},
    {"category": "Smartphones", "name": "Samsung Galaxy S23 FE 5G (Mint)", "brand": "Samsung", "sellers": ["Samsung India", "Amazon.in"], "base_price": 35999},
    {"category": "Smartphones", "name": "Samsung Galaxy M34 5G (Prism Silver)", "brand": "Samsung", "sellers": ["STPL", "RetailNet"], "base_price": 15999},
    {"category": "Smartphones", "name": "OnePlus 12 (Flowy Emerald, 16GB RAM)", "brand": "OnePlus", "sellers": ["Darshita Electronics", "OnePlus Store"], "base_price": 64999},
    {"category": "Smartphones", "name": "OnePlus 12R (Cool Blue, 8GB RAM)", "brand": "OnePlus", "sellers": ["Darshita Electronics", "Electro Saver"], "base_price": 38999},
    {"category": "Smartphones", "name": "OnePlus Nord CE 3 Lite 5G", "brand": "OnePlus", "sellers": ["Darshita Electronics", "Amazon.in"], "base_price": 17999},
    {"category": "Smartphones", "name": "Google Pixel 8 Pro (Bay, 128 GB)", "brand": "Google", "sellers": ["Google Store", "Flipkart"], "base_price": 94999},
    {"category": "Smartphones", "name": "Google Pixel 7a (Charcoal)", "brand": "Google", "sellers": ["Google Store", "Electronics Bazaar"], "base_price": 34999},
    {"category": "Smartphones", "name": "Nothing Phone (2a) 5G (Black, 8GB RAM)", "brand": "Nothing", "sellers": ["Nothing India", "Flipkart"], "base_price": 23999},
    {"category": "Smartphones", "name": "Xiaomi Redmi Note 13 Pro 5G", "brand": "Redmi", "sellers": ["Xiaomi Store", "Amazon.in"], "base_price": 25999},
    {"category": "Smartphones", "name": "Xiaomi 14 (Black, 12GB RAM)", "brand": "Xiaomi", "sellers": ["Xiaomi Store", "RetailNet"], "base_price": 69999},
    {"category": "Smartphones", "name": "Realme 12 Pro+ 5G (Submarine Blue)", "brand": "Realme", "sellers": ["Realme Official", "Flipkart"], "base_price": 28999},
    {"category": "Smartphones", "name": "iQOO 12 5G (Alpha, 12GB RAM)", "brand": "iQOO", "sellers": ["iQOO Official", "Amazon.in"], "base_price": 52999},
    {"category": "Smartphones", "name": "Motorola Edge 40 Neo (Caneel Bay)", "brand": "Motorola", "sellers": ["Motorola India", "Flipkart"], "base_price": 22999},
    {"category": "Smartphones", "name": "POCO X6 Pro 5G (Yellow, 8GB RAM)", "brand": "POCO", "sellers": ["POCO India", "Flipkart"], "base_price": 24999},

    # --- LAPTOPS (20) ---
    {"category": "Laptops", "name": "Apple MacBook Air M2 (13.6-inch, 256GB)", "brand": "Apple", "sellers": ["Appario Retail", "Imagine Store"], "base_price": 72990, "asin": "B0B3C9ZHJZ", "flipkart_pid": "COMGFB2GMTWYR9RB"},
    {"category": "Laptops", "name": "Apple MacBook Air M1 (13.3-inch, 256GB)", "brand": "Apple", "sellers": ["Appario Retail", "Croma"], "base_price": 65990, "asin": "B08N5W4NNB", "flipkart_pid": "COMGZN3S7G2K9F6H"},
    {"category": "Laptops", "name": "Apple MacBook Pro M3 (14-inch, 512GB)", "brand": "Apple", "sellers": ["Appario Retail", "Imagine Store"], "base_price": 169900},
    {"category": "Laptops", "name": "Dell XPS 13 Plus (Core i7, 16GB)", "brand": "Dell", "sellers": ["Dell Express", "Cloudtail"], "base_price": 189990},
    {"category": "Laptops", "name": "Dell Inspiron 15 (Core i5, 8GB)", "brand": "Dell", "sellers": ["Dell Express", "Amazon.in"], "base_price": 45990},
    {"category": "Laptops", "name": "HP Pavilion 15 (Ryzen 5, 8GB)", "brand": "HP", "sellers": ["HP India", "Appario"], "base_price": 54990},
    {"category": "Laptops", "name": "HP Spectre x360 (Core i7, 16GB)", "brand": "HP", "sellers": ["HP India", "Amazon.in"], "base_price": 145990},
    {"category": "Laptops", "name": "ASUS ROG Zephyrus G14 (Ryzen 9)", "brand": "ASUS", "sellers": ["Appario", "GameNation"], "base_price": 145000},
    {"category": "Laptops", "name": "ASUS Vivobook 16 (Core i5)", "brand": "ASUS", "sellers": ["Appario", "Cloudtail"], "base_price": 59990},
    {"category": "Laptops", "name": "ASUS TUF Gaming F15 (Core i5)", "brand": "ASUS", "sellers": ["Appario", "Flipkart"], "base_price": 55990},
    {"category": "Laptops", "name": "Lenovo IdeaPad Slim 3 (Core i3)", "brand": "Lenovo", "sellers": ["Appario", "Amazon.in"], "base_price": 34990},
    {"category": "Laptops", "name": "Lenovo Legion 5 Pro (Ryzen 7)", "brand": "Lenovo", "sellers": ["Lenovo Official", "Appario"], "base_price": 119990},
    {"category": "Laptops", "name": "Acer Swift Go 14 OLED (Core i5)", "brand": "Acer", "sellers": ["Acer India", "Flipkart"], "base_price": 64990},
    {"category": "Laptops", "name": "Acer Nitro V Gaming (Core i5)", "brand": "Acer", "sellers": ["Acer India", "Amazon.in"], "base_price": 74990},
    {"category": "Laptops", "name": "Microsoft Surface Laptop 5", "brand": "Microsoft", "sellers": ["Microsoft Store", "Appario"], "base_price": 105990},
    {"category": "Laptops", "name": "Samsung Galaxy Book 4 Pro", "brand": "Samsung", "sellers": ["Samsung Shop", "Amazon.in"], "base_price": 139990},
    {"category": "Laptops", "name": "MSI GF63 Thin (Core i5)", "brand": "MSI", "sellers": ["MSI Official", "Flipkart"], "base_price": 49990},
    {"category": "Laptops", "name": "Lenovo Yoga Slim 7", "brand": "Lenovo", "sellers": ["Lenovo Official", "Appario"], "base_price": 99990},
    {"category": "Laptops", "name": "HP Victus Gaming (Ryzen 5)", "brand": "HP", "sellers": ["HP India", "Amazon.in"], "base_price": 62990},
    {"category": "Laptops", "name": "Xiaomi Notebook Pro 120G", "brand": "Xiaomi", "sellers": ["Xiaomi Store", "Amazon.in"], "base_price": 69999},

    # --- HEADPHONES (20) ---
    {"category": "Headphones", "name": "Sony WH-1000XM5 Noise Cancelling", "brand": "Sony", "sellers": ["Appario", "Cloudtail"], "base_price": 26990, "asin": "B09XS7JWHH"},
    {"category": "Headphones", "name": "Sony WH-1000XM4 Noise Cancelling", "brand": "Sony", "sellers": ["Appario", "Amazon.in"], "base_price": 19990, "asin": "B0863TXGM3"},
    {"category": "Headphones", "name": "Sony WF-1000XM5 Earbuds", "brand": "Sony", "sellers": ["Appario", "Croma"], "base_price": 21990},
    {"category": "Headphones", "name": "Bose QuietComfort Ultra", "brand": "Bose", "sellers": ["Bose India", "Appario"], "base_price": 29900},
    {"category": "Headphones", "name": "Apple AirPods Pro (2nd Gen)", "brand": "Apple", "sellers": ["Imagine", "Appario"], "base_price": 22900},
    {"category": "Headphones", "name": "Apple AirPods (3rd Gen)", "brand": "Apple", "sellers": ["Imagine", "Flipkart"], "base_price": 18900},
    {"category": "Headphones", "name": "Samsung Galaxy Buds 2 Pro", "brand": "Samsung", "sellers": ["Samsung Shop", "Amazon.in"], "base_price": 11990},
    {"category": "Headphones", "name": "OnePlus Buds 3", "brand": "OnePlus", "sellers": ["OnePlus Store", "Amazon.in"], "base_price": 5499},
    {"category": "Headphones", "name": "Realme Buds Air 5 Pro", "brand": "Realme", "sellers": ["Realme Store", "Flipkart"], "base_price": 4999},
    {"category": "Headphones", "name": "JBL Tune 770NC Wireless", "brand": "JBL", "sellers": ["JBL India", "Amazon.in"], "base_price": 5999},
    {"category": "Headphones", "name": "JBL Flip 6 Bluetooth Speaker", "brand": "JBL", "sellers": ["JBL India", "Appario"], "base_price": 9999},
    {"category": "Headphones", "name": "boAt Rockerz 450 Bluetooth", "brand": "boAt", "sellers": ["boAt Official", "Flipkart"], "base_price": 1499},
    {"category": "Headphones", "name": "boAt Airdopes 141", "brand": "boAt", "sellers": ["boAt Official", "Amazon.in"], "base_price": 1299},
    {"category": "Headphones", "name": "Noise VS104 Earbuds", "brand": "Noise", "sellers": ["Noise Store", "Flipkart"], "base_price": 1199},
    {"category": "Headphones", "name": "Sennheiser Momentum 4", "brand": "Sennheiser", "sellers": ["Sennheiser India", "Amazon.in"], "base_price": 24990},
    {"category": "Headphones", "name": "Marshall Major IV", "brand": "Marshall", "sellers": ["Marshall Store", "Appario"], "base_price": 11999},
    {"category": "Headphones", "name": "Logitech G435 Gaming Headset", "brand": "Logitech", "sellers": ["Appario", "Cloudtail"], "base_price": 6995},
    {"category": "Headphones", "name": "Razer BlackShark V2 X", "brand": "Razer", "sellers": ["Appario", "Elite Gamers"], "base_price": 4999},
    {"category": "Headphones", "name": "HyperX Cloud Stinger 2", "brand": "HyperX", "sellers": ["Appario", "Amazon.in"], "base_price": 3890},
    {"category": "Headphones", "name": "Boult Audio Z40", "brand": "Boult", "sellers": ["Boult Store", "Flipkart"], "base_price": 1399},

    # --- SHOES (20) ---
    {"category": "Shoes", "name": "Nike Air Jordan 1 High OG", "brand": "Nike", "sellers": ["Nike Official", "SuperKicks"], "base_price": 16995, "asin": "B0CMZM8K93", "flipkart_pid": "SHO2F9923842"},
    {"category": "Shoes", "name": "Nike Air Max 90", "brand": "Nike", "sellers": ["Nike Official", "Myntra"], "base_price": 11895},
    {"category": "Shoes", "name": "Nike Pegasus 40 Running", "brand": "Nike", "sellers": ["Nike Official", "Amazon.in"], "base_price": 11995},
    {"category": "Shoes", "name": "Adidas Ultraboost Light", "brand": "Adidas", "sellers": ["Adidas India", "Cloudtail"], "base_price": 16999},
    {"category": "Shoes", "name": "Adidas Superstar Original", "brand": "Adidas", "sellers": ["Adidas India", "Myntra"], "base_price": 8999},
    {"category": "Shoes", "name": "Adidas Samba OG", "brand": "Adidas", "sellers": ["Adidas India", "VegNonVeg"], "base_price": 10999},
    {"category": "Shoes", "name": "Puma Nitro Runners", "brand": "Puma", "sellers": ["Puma Store", "RetailNet"], "base_price": 12999},
    {"category": "Shoes", "name": "Puma Softride Sophia", "brand": "Puma", "sellers": ["Puma Store", "Amazon.in"], "base_price": 5499},
    {"category": "Shoes", "name": "Reebok Classic Leather", "brand": "Reebok", "sellers": ["Reebok India", "Myntra"], "base_price": 6599},
    {"category": "Shoes", "name": "Reebok Nano X3 Training", "brand": "Reebok", "sellers": ["Reebok India", "Amazon.in"], "base_price": 13999},
    {"category": "Shoes", "name": "New Balance 574", "brand": "New Balance", "sellers": ["New Balance India", "Myntra"], "base_price": 10999},
    {"category": "Shoes", "name": "New Balance 550", "brand": "New Balance", "sellers": ["New Balance India", "VegNonVeg"], "base_price": 14999},
    {"category": "Shoes", "name": "Skechers Go Walk", "brand": "Skechers", "sellers": ["Skechers India", "Amazon.in"], "base_price": 5999},
    {"category": "Shoes", "name": "Asics Gel-Kayano 30", "brand": "Asics", "sellers": ["Asics India", "Amazon.in"], "base_price": 16999},
    {"category": "Shoes", "name": "Bata Formal Shoes (Black)", "brand": "Bata", "sellers": ["Bata India", "Amazon.in"], "base_price": 1999},
    {"category": "Shoes", "name": "Hush Puppies Leather Loafers", "brand": "Hush Puppies", "sellers": ["Bata India", "Myntra"], "base_price": 5999},
    {"category": "Shoes", "name": "Crocs Classic Clog", "brand": "Crocs", "sellers": ["Crocs India", "Amazon.in"], "base_price": 3495},
    {"category": "Shoes", "name": "Red Tape Sports Shoes", "brand": "Red Tape", "sellers": ["Red Tape", "Flipkart"], "base_price": 1799},
    {"category": "Shoes", "name": "Campus Micra Running Shoes", "brand": "Campus", "sellers": ["Campus Shoes", "Amazon.in"], "base_price": 1199},
    {"category": "Shoes", "name": "Sparx Canvas Sneakers", "brand": "Sparx", "sellers": ["Relaxo", "Flipkart"], "base_price": 899},

    # --- WATCHES (20) ---
    {"category": "Watches", "name": "Apple Watch Series 9 (GPS, 45mm)", "brand": "Apple", "sellers": ["Imagine", "Appario"], "base_price": 44900},
    {"category": "Watches", "name": "Apple Watch SE (2nd Gen)", "brand": "Apple", "sellers": ["Imagine", "Amazon.in"], "base_price": 29900},
    {"category": "Watches", "name": "Samsung Galaxy Watch 6 Classic", "brand": "Samsung", "sellers": ["Samsung Shop", "STPL"], "base_price": 34999},
    {"category": "Watches", "name": "Samsung Galaxy Watch 4", "brand": "Samsung", "sellers": ["Samsung Shop", "Flipkart"], "base_price": 11499},
    {"category": "Watches", "name": "Fossil Gen 6 Smartwatch", "brand": "Fossil", "sellers": ["Fossil India", "Amazon.in"], "base_price": 23995},
    {"category": "Watches", "name": "Fossil Grant Chronograph", "brand": "Fossil", "sellers": ["Fossil India", "Myntra"], "base_price": 11995},
    {"category": "Watches", "name": "Titan Neo Analog Watch", "brand": "Titan", "sellers": ["Titan Company", "Amazon.in"], "base_price": 5995},
    {"category": "Watches", "name": "Titan Raga Women's Watch", "brand": "Titan", "sellers": ["Titan Company", "Myntra"], "base_price": 8495},
    {"category": "Watches", "name": "Casio G-Shock GA-2100", "brand": "Casio", "sellers": ["Casio India", "Amazon.in"], "base_price": 9995},
    {"category": "Watches", "name": "Casio Vintage Series", "brand": "Casio", "sellers": ["Casio India", "Flipkart"], "base_price": 1995},
    {"category": "Watches", "name": "Fastrack Reflex Play", "brand": "Fastrack", "sellers": ["Titan Company", "Amazon.in"], "base_price": 4495},
    {"category": "Watches", "name": "Noise ColorFit Pro 4", "brand": "Noise", "sellers": ["Noise Store", "Flipkart"], "base_price": 3499},
    {"category": "Watches", "name": "boAt Xtend Smartwatch", "brand": "boAt", "sellers": ["boAt Official", "Amazon.in"], "base_price": 2299},
    {"category": "Watches", "name": "Fire-Boltt Phoenix", "brand": "Fire-Boltt", "sellers": ["Fire-Boltt", "Amazon.in"], "base_price": 1799},
    {"category": "Watches", "name": "Garmin Forerunner 245", "brand": "Garmin", "sellers": ["Garmin India", "Amazon.in"], "base_price": 31990},
    {"category": "Watches", "name": "Amazfit GTR 4", "brand": "Amazfit", "sellers": ["Amazfit India", "Flipkart"], "base_price": 17999},
    {"category": "Watches", "name": "Daniel Wellington Classic Sheffield", "brand": "DW", "sellers": ["DW Official", "Myntra"], "base_price": 15499},
    {"category": "Watches", "name": "Michael Kors Parker Watch", "brand": "Michael Kors", "sellers": ["Fossil India", "Amazon.in"], "base_price": 19995},
    {"category": "Watches", "name": "Tommy Hilfiger Analog Watch", "brand": "Tommy Hilfiger", "sellers": ["Titan Company", "Myntra"], "base_price": 9995},
    {"category": "Watches", "name": "Timex Weekender", "brand": "Timex", "sellers": ["Timex India", "Flipkart"], "base_price": 3995},

    # --- BOOKS (20) ---
    {"category": "Books", "name": "Atomic Habits (James Clear)", "brand": "Penguin", "sellers": ["Cocoblu", "uRead"], "base_price": 575},
    {"category": "Books", "name": "The Psychology of Money", "brand": "Jaico", "sellers": ["Cocoblu", "Bookswagon"], "base_price": 425},
    {"category": "Books", "name": "Ikigai: The Japanese Secret", "brand": "Penguin", "sellers": ["Amazing Buy", "Cocoblu"], "base_price": 525},
    {"category": "Books", "name": "Rich Dad Poor Dad", "brand": "Pluto", "sellers": ["Cocoblu", "Amazon.in"], "base_price": 450},
    {"category": "Books", "name": "The Alchemist (Paulo Coelho)", "brand": "Harper", "sellers": ["Cocoblu", "uRead"], "base_price": 350},
    {"category": "Books", "name": "It Ends With Us (Colleen Hoover)", "brand": "Simon", "sellers": ["Cocoblu", "Flipkart"], "base_price": 499},
    {"category": "Books", "name": "Sapiens: A Brief History of Humankind", "brand": "Vintage", "sellers": ["Cocoblu", "Amazon.in"], "base_price": 650},
    {"category": "Books", "name": "Thinking, Fast and Slow", "brand": "Penguin", "sellers": ["Cocoblu", "uRead"], "base_price": 550},
    {"category": "Books", "name": "The Subtle Art of Not Giving a F*ck", "brand": "Harper", "sellers": ["Cocoblu", "Amazon.in"], "base_price": 450},
    {"category": "Books", "name": "Harry Potter and the Sorcerer's Stone", "brand": "Bloomsbury", "sellers": ["Cocoblu", "Flipkart"], "base_price": 550},
    {"category": "Books", "name": "Lord of the Rings: Fellowship of the Ring", "brand": "Harper", "sellers": ["Cocoblu", "Amazon.in"], "base_price": 699},
    {"category": "Books", "name": "1984 (George Orwell)", "brand": "Penguin", "sellers": ["Cocoblu", "uRead"], "base_price": 250},
    {"category": "Books", "name": "To Kill a Mockingbird", "brand": "Vintage", "sellers": ["Cocoblu", "Amazon.in"], "base_price": 350},
    {"category": "Books", "name": "The Great Gatsby", "brand": "Penguin", "sellers": ["Cocoblu", "uRead"], "base_price": 225},
    {"category": "Books", "name": "Doglapan (Ashneer Grover)", "brand": "Penguin", "sellers": ["Cocoblu", "Amazon.in"], "base_price": 450},
    {"category": "Books", "name": "Karma: A Yogi's Guide to Crafting Your Destiny", "brand": "Penguin", "sellers": ["Cocoblu", "Flipkart"], "base_price": 325},
    {"category": "Books", "name": "Wings of Fire (APJ Abdul Kalam)", "brand": "Universities Press", "sellers": ["Cocoblu", "Amazon.in"], "base_price": 325},
    {"category": "Books", "name": "Train to Pakistan", "brand": "Penguin", "sellers": ["Cocoblu", "uRead"], "base_price": 225},
    {"category": "Books", "name": "The Guide (R.K. Narayan)", "brand": "Penguin", "sellers": ["Cocoblu", "Amazon.in"], "base_price": 275},
    {"category": "Books", "name": "God of Small Things", "brand": "Penguin", "sellers": ["Cocoblu", "Flipkart"], "base_price": 450},

    # --- HANDBAGS (20) ---
    {"category": "Handbags", "name": "Lavie Women's Betula Tote Bag", "brand": "Lavie", "sellers": ["Lavie Official", "Cloudtail"], "base_price": 1399},
    {"category": "Handbags", "name": "Caprese Women's Satchel (Pink)", "brand": "Caprese", "sellers": ["Caprese Store", "RetailNet"], "base_price": 2799},
    {"category": "Handbags", "name": "Baggit Women's Tote Handbag", "brand": "Baggit", "sellers": ["Baggit Online", "Cloudtail"], "base_price": 1599},
    {"category": "Handbags", "name": "Hidesign Women's Leather Bag", "brand": "Hidesign", "sellers": ["Hidesign", "Amazon.in"], "base_price": 7495},
    {"category": "Handbags", "name": "Zouk Office Laptop Bag (Paisley)", "brand": "Zouk", "sellers": ["Zouk Online", "Amazon.in"], "base_price": 2399},
    {"category": "Handbags", "name": "Aldo Women's Satchel", "brand": "Aldo", "sellers": ["Aldo India", "Myntra"], "base_price": 8999},
    {"category": "Handbags", "name": "Lino Perros Women's Clutch", "brand": "Lino Perros", "sellers": ["Lino Perros", "Amazon.in"], "base_price": 1495},
    {"category": "Handbags", "name": "Steve Madden Crossbody Bag", "brand": "Steve Madden", "sellers": ["Steve Madden", "Ajio"], "base_price": 7999},
    {"category": "Handbags", "name": "Da Milano Leather Hnadbag", "brand": "Da Milano", "sellers": ["Da Milano", "Flipkart"], "base_price": 12999},
    {"category": "Handbags", "name": "Fostelo Women's Shoulder Bag", "brand": "Fostelo", "sellers": ["Fostelo", "Amazon.in"], "base_price": 699},
    {"category": "Handbags", "name": "Fastrack Women's Tote", "brand": "Fastrack", "sellers": ["Titan Company", "Myntra"], "base_price": 1895},
    {"category": "Handbags", "name": "Accessorize London Sling Bag", "brand": "Accessorize", "sellers": ["Accessorize", "Amazon.in"], "base_price": 3495},
    {"category": "Handbags", "name": "Guess Women's Handbag", "brand": "Guess", "sellers": ["Guess India", "Ajio"], "base_price": 11999},
    {"category": "Handbags", "name": "Van Heusen Women's Bag", "brand": "Van Heusen", "sellers": ["Madura Fashion", "Myntra"], "base_price": 2499},
    {"category": "Handbags", "name": "Allen Solly Women's Handbag", "brand": "Allen Solly", "sellers": ["Madura Fashion", "Amazon.in"], "base_price": 2199},
    {"category": "Handbags", "name": "Diana Korr Women's Satchel", "brand": "Diana Korr", "sellers": ["Diana Korr", "Flipkart"], "base_price": 1999},
    {"category": "Handbags", "name": "Miraggio Women's Tote", "brand": "Miraggio", "sellers": ["Miraggio", "Amazon.in"], "base_price": 2999},
    {"category": "Handbags", "name": "Peperone Women's HandBag", "brand": "Peperone", "sellers": ["Peperone", "Myntra"], "base_price": 1599},
    {"category": "Handbags", "name": "Esbeda Women's Handbag", "brand": "Esbeda", "sellers": ["Esbeda", "Amazon.in"], "base_price": 2490},
    {"category": "Handbags", "name": "Isiya Women's Handbag Combo", "brand": "Isiya", "sellers": ["Isiya", "Flipkart"], "base_price": 999},

    # --- KITCHEN (20) ---
    {"category": "Kitchen", "name": "Prestige 3L Pressure Cooker (Svachh)", "brand": "Prestige", "sellers": ["TTK Prestige", "Cloudtail"], "base_price": 1650},
    {"category": "Kitchen", "name": "Prestige Induction Cooktop PIC 6.1", "brand": "Prestige", "sellers": ["TTK Prestige", "Amazon.in"], "base_price": 2999},
    {"category": "Kitchen", "name": "Milton Thermosteel Bottle (1L)", "brand": "Milton", "sellers": ["Milton Official", "Cloudtail"], "base_price": 950},
    {"category": "Kitchen", "name": "Milton Lunch Box (3 Containers)", "brand": "Milton", "sellers": ["Milton Official", "Amazon.in"], "base_price": 699},
    {"category": "Kitchen", "name": "Pigeon Gas Stove (3 Burner)", "brand": "Pigeon", "sellers": ["Pigeon Store", "RetailNet"], "base_price": 3299},
    {"category": "Kitchen", "name": "Pigeon Non-Stick Fry Pan", "brand": "Pigeon", "sellers": ["Pigeon Store", "Amazon.in"], "base_price": 599},
    {"category": "Kitchen", "name": "Hawkins Contura Pressure Cooker 3L", "brand": "Hawkins", "sellers": ["Hawkins", "Cloudtail"], "base_price": 1850},
    {"category": "Kitchen", "name": "Bajaj Rex Mixer Grinder 500W", "brand": "Bajaj", "sellers": ["Bajaj Electricals", "Amazon.in"], "base_price": 2299},
    {"category": "Kitchen", "name": "Philips HL7756 Mixer Grinder 750W", "brand": "Philips", "sellers": ["Philips India", "Cloudtail"], "base_price": 3999},
    {"category": "Kitchen", "name": "Wonderchef Nutri-Blend Blender", "brand": "Wonderchef", "sellers": ["Wonderchef", "Amazon.in"], "base_price": 2899},
    {"category": "Kitchen", "name": "Kent Supreme RO Water Purifier", "brand": "Kent", "sellers": ["Kent", "Cloudtail"], "base_price": 14999},
    {"category": "Kitchen", "name": "Eureka Forbes Aquaguard Ritz", "brand": "Eureka Forbes", "sellers": ["Eureka Forbes", "Amazon.in"], "base_price": 16999},
    {"category": "Kitchen", "name": "Cello Opalware Dinner Set (35 Pcs)", "brand": "Cello", "sellers": ["Cello World", "Amazon.in"], "base_price": 2999},
    {"category": "Kitchen", "name": "Borosil Glass Microwave Safe Bowl", "brand": "Borosil", "sellers": ["Borosil", "Cloudtail"], "base_price": 695},
    {"category": "Kitchen", "name": "Ganesh Chopper Vegetable Cutter", "brand": "Ganesh", "sellers": ["Ganesh", "Flipkart"], "base_price": 299},
    {"category": "Kitchen", "name": "Butterfly Jet Elite Mixer Grinder", "brand": "Butterfly", "sellers": ["Butterfly", "Amazon.in"], "base_price": 2799},
    {"category": "Kitchen", "name": "Lifelong Gas Stove (2 Burner)", "brand": "Lifelong", "sellers": ["Lifelong", "Cloudtail"], "base_price": 1499},
    {"category": "Kitchen", "name": "Spotzero by Milton Spin Mop", "brand": "Milton", "sellers": ["Milton", "Amazon.in"], "base_price": 1299},
    {"category": "Kitchen", "name": "Signoraware Water Bottle set", "brand": "Signoraware", "sellers": ["Signoraware", "Flipkart"], "base_price": 499},
    {"category": "Kitchen", "name": "Tefal Non-Stick Tawa", "brand": "Tefal", "sellers": ["Tefal", "Amazon.in"], "base_price": 999},

    # --- GROCERY (20) ---
    {"category": "Grocery", "name": "Tata Salt (1kg)", "brand": "Tata", "sellers": ["BigBasket", "Cloudtail"], "base_price": 28},
    {"category": "Grocery", "name": "Tata Tea Gold (500g)", "brand": "Tata", "sellers": ["BigBasket", "Amazon.in"], "base_price": 350},
    {"category": "Grocery", "name": "Amul Butter (500g)", "brand": "Amul", "sellers": ["Amul Store", "Fresh Basket"], "base_price": 275},
    {"category": "Grocery", "name": "Amul Cheese Slices (200g)", "brand": "Amul", "sellers": ["Amul Store", "BigBasket"], "base_price": 135},
    {"category": "Grocery", "name": "Maggi 2-Minute Noodles (Pack of 12)", "brand": "Maggi", "sellers": ["Nestle Cloud", "BigBasket"], "base_price": 168},
    {"category": "Grocery", "name": "Coca-Cola Soft Drink (1.25L)", "brand": "Coca-Cola", "sellers": ["Coca-Cola", "BigBasket"], "base_price": 65},
    {"category": "Grocery", "name": "Nescafe Classic Coffee (100g)", "brand": "Nescafe", "sellers": ["Nestle Cloud", "Amazon.in"], "base_price": 320},
    {"category": "Grocery", "name": "Bru Instant Coffee (100g)", "brand": "Bru", "sellers": ["Unilever", "BigBasket"], "base_price": 290},
    {"category": "Grocery", "name": "Fortune Sunlite Sunflower Oil (1L)", "brand": "Fortune", "sellers": ["Fortune Foods", "Cloudtail"], "base_price": 150},
    {"category": "Grocery", "name": "Aashirvaad Shudh Chakki Atta (5kg)", "brand": "Aashirvaad", "sellers": ["ITC Store", "BigBasket"], "base_price": 260},
    {"category": "Grocery", "name": "Daawat Rozana Basmati Rice (5kg)", "brand": "Daawat", "sellers": ["Daawat", "Amazon.in"], "base_price": 399},
    {"category": "Grocery", "name": "India Gate Basmati Rice (5kg)", "brand": "India Gate", "sellers": ["India Gate", "BigBasket"], "base_price": 450},
    {"category": "Grocery", "name": "Tata Sampann Toor Dal (1kg)", "brand": "Tata Sampann", "sellers": ["Tata Consumer", "Amazon.in"], "base_price": 160},
    {"category": "Grocery", "name": "Dabur Honey (500g)", "brand": "Dabur", "sellers": ["Dabur", "BigBasket"], "base_price": 210},
    {"category": "Grocery", "name": "Kissan Tomato Ketchup (1kg)", "brand": "Kissan", "sellers": ["Unilever", "Amazon.in"], "base_price": 140},
    {"category": "Grocery", "name": "Britannia Good Day Biscuits (600g)", "brand": "Britannia", "sellers": ["Britannia", "BigBasket"], "base_price": 90},
    {"category": "Grocery", "name": "Parle-G Gold Biscuits (1kg)", "brand": "Parle", "sellers": ["Parle", "Amazon.in"], "base_price": 110},
    {"category": "Grocery", "name": "Kellogg's Corn Flakes (475g)", "brand": "Kelloggs", "sellers": ["Kelloggs", "BigBasket"], "base_price": 195},
    {"category": "Grocery", "name": "Quaker Oats (1kg)", "brand": "Quaker", "sellers": ["Quaker", "Amazon.in"], "base_price": 199},
    {"category": "Grocery", "name": "Cadbury Dairy Milk Silk (150g)", "brand": "Cadbury", "sellers": ["Mondelez", "BigBasket"], "base_price": 180},
    {"category": "Grocery", "name": "Coca-Cola Soft Drink (1.25L)", "brand": "Coca-Cola", "sellers": ["Coca-Cola", "BigBasket"], "base_price": 65},

    # --- PERSONAL CARE (20) ---
    {"category": "Personal Care", "name": "Nivea Body Lotion (400ml)", "brand": "Nivea", "sellers": ["Nivea India", "Cloudtail"], "base_price": 399},
    {"category": "Personal Care", "name": "Nivea Men Facewash (100g)", "brand": "Nivea", "sellers": ["Nivea India", "Amazon.in"], "base_price": 199},
    {"category": "Personal Care", "name": "Dove Intense Repair Shampoo (650ml)", "brand": "Dove", "sellers": ["Unilever", "Cloudtail"], "base_price": 649},
    {"category": "Personal Care", "name": "Dove Body Wash (800ml)", "brand": "Dove", "sellers": ["Unilever", "Amazon.in"], "base_price": 399},
    {"category": "Personal Care", "name": "Colgate Strong Teeth Toothpaste (500g)", "brand": "Colgate", "sellers": ["Colgate", "Cloudtail"], "base_price": 260},
    {"category": "Personal Care", "name": "Sensodyne Fresh Mint", "brand": "Sensodyne", "sellers": ["GSK Consumer", "Amazon.in"], "base_price": 190},
    {"category": "Personal Care", "name": "Dettol Liquid Handwash (750ml)", "brand": "Dettol", "sellers": ["Reckitt", "BigBasket"], "base_price": 139},
    {"category": "Personal Care", "name": "Pears Pure & Gentle Soap (3x125g)", "brand": "Pears", "sellers": ["Unilever", "Amazon.in"], "base_price": 240},
    {"category": "Personal Care", "name": "Head & Shoulders Anti-Dandruff (650ml)", "brand": "H&S", "sellers": ["P&G", "Cloudtail"], "base_price": 630},
    {"category": "Personal Care", "name": "Parachute Coconut Oil (500ml)", "brand": "Parachute", "sellers": ["Marico", "BigBasket"], "base_price": 220},
    {"category": "Personal Care", "name": "Himalaya Purifying Neem Face Wash", "brand": "Himalaya", "sellers": ["Himalaya", "Amazon.in"], "base_price": 250},
    {"category": "Personal Care", "name": "Garnier Men Acno Fight", "brand": "Garnier", "sellers": ["Loreal", "Flipkart"], "base_price": 199},
    {"category": "Personal Care", "name": "L'Oreal Paris Total Repair 5", "brand": "Loreal", "sellers": ["Loreal", "Amazon.in"], "base_price": 499},
    {"category": "Personal Care", "name": "Vaseline Intense Care Lotion (400ml)", "brand": "Vaseline", "sellers": ["Unilever", "BigBasket"], "base_price": 349},
    {"category": "Personal Care", "name": "Gillette Mach 3 Razor", "brand": "Gillette", "sellers": ["P&G", "Amazon.in"], "base_price": 599},
    {"category": "Personal Care", "name": "Old Spice After Shave", "brand": "Old Spice", "sellers": ["P&G", "Flipkart"], "base_price": 350},
    {"category": "Personal Care", "name": "Axe Dark Temptation Web Deodorant", "brand": "Axe", "sellers": ["Unilever", "Amazon.in"], "base_price": 199},
    {"category": "Personal Care", "name": "Fogg Scent Impressio", "brand": "Fogg", "sellers": ["Vini Cosmetics", "Flipkart"], "base_price": 499},
    {"category": "Personal Care", "name": "Mamaearth Onion Hair Oil", "brand": "Mamaearth", "sellers": ["Mamaearth", "Amazon.in"], "base_price": 399},
    {"category": "Personal Care", "name": "Wow Skin Science Apple Cider Vinegar", "brand": "Wow", "sellers": ["Wow Skin", "Flipkart"], "base_price": 399},

    # --- HOUSEHOLD (20) ---
    {"category": "Household", "name": "Surf Excel Matic Top Load (2kg)", "brand": "Surf Excel", "sellers": ["Unilever", "Cloudtail"], "base_price": 499},
    {"category": "Household", "name": "Surf Excel Easy Wash (1.5kg)", "brand": "Surf Excel", "sellers": ["Unilever", "BigBasket"], "base_price": 199},
    {"category": "Household", "name": "Ariel Matic Liquid Detergent (2L)", "brand": "Ariel", "sellers": ["P&G", "Amazon.in"], "base_price": 430},
    {"category": "Household", "name": "Tide Plus Detergent Powder (3kg)", "brand": "Tide", "sellers": ["P&G", "BigBasket"], "base_price": 350},
    {"category": "Household", "name": "Vim Dishwash Gel (750ml)", "brand": "Vim", "sellers": ["Unilever", "BigBasket"], "base_price": 215},
    {"category": "Household", "name": "Vim Bar (500g)", "brand": "Vim", "sellers": ["Unilever", "Amazon.in"], "base_price": 25},
    {"category": "Household", "name": "Harpic Power Plus Toilet Cleaner (1L)", "brand": "Harpic", "sellers": ["Reckitt", "Cloudtail"], "base_price": 210},
    {"category": "Household", "name": "Domex Fresh Guard (500ml)", "brand": "Domex", "sellers": ["Unilever", "BigBasket"], "base_price": 110},
    {"category": "Household", "name": "Lizol Floor Cleaner (2L)", "brand": "Lizol", "sellers": ["Reckitt", "Amazon.in"], "base_price": 380},
    {"category": "Household", "name": "Colin Glass Cleaner (500ml)", "brand": "Colin", "sellers": ["Reckitt", "BigBasket"], "base_price": 105},
    {"category": "Household", "name": "Odonil Room Freshener Block", "brand": "Odonil", "sellers": ["Dabur", "Amazon.in"], "base_price": 55},
    {"category": "Household", "name": "Godrej Aer Pocket", "brand": "Godrej", "sellers": ["Godrej", "BigBasket"], "base_price": 60},
    {"category": "Household", "name": "Comfort Fabric Conditioner (860ml)", "brand": "Comfort", "sellers": ["Unilever", "Amazon.in"], "base_price": 240},
    {"category": "Household", "name": "Scotch-Brite Scrub Pad (Pack of 3)", "brand": "Scotch-Brite", "sellers": ["3M India", "BigBasket"], "base_price": 40},
    {"category": "Household", "name": "Duracell Ultra AA Batteries (4 Pcs)", "brand": "Duracell", "sellers": ["Duracell", "Amazon.in"], "base_price": 180},
    {"category": "Household", "name": "Hit Cockroach Killer Spray", "brand": "Hit", "sellers": ["Godrej", "BigBasket"], "base_price": 225},
    {"category": "Household", "name": "All Out Mosquito Repellent Refill", "brand": "All Out", "sellers": ["SC Johnson", "Amazon.in"], "base_price": 90},
    {"category": "Household", "name": "Gala No Dust Broom", "brand": "Gala", "sellers": ["Gala", "BigBasket"], "base_price": 170},
    {"category": "Household", "name": "Shalimar Garbage Bags (Medium)", "brand": "Shalimar", "sellers": ["Shalimar", "Amazon.in"], "base_price": 140},
    {"category": "Household", "name": "Cello Kleeno Floor Wiper", "brand": "Cello", "sellers": ["Cello", "Flipkart"], "base_price": 299}
]

# Define which platforms are relevant for each category
CATEGORY_PLATFORMS = {
    "Smartphones": ["Amazon", "Flipkart", "Croma", "Reliance Digital"],
    "Laptops": ["Amazon", "Flipkart", "Croma", "Reliance Digital"],
    "Headphones": ["Amazon", "Flipkart", "Croma", "Reliance Digital"], 
    "Shoes": ["Amazon", "Flipkart", "Myntra", "Ajio", "SuperKicks", "VegNonVeg"],
    "Watches": ["Amazon", "Flipkart", "Croma", "Myntra", "Ajio"], 
    "Cameras": ["Amazon", "Flipkart", "Croma", "Reliance Digital"],
    "Gaming Consoles": ["Amazon", "Flipkart", "Croma", "Reliance Digital"],
    "Kitchen": ["Amazon", "Flipkart", "Blinkit", "Instamart", "Zepto", "Bigbasket"],
    "Furniture": ["Amazon", "Flipkart", "Pepperfry"],
    "Clothes": ["Amazon", "Flipkart", "Myntra", "Ajio"],
    "Skin Care": ["Amazon", "Flipkart", "Nykaa", "Blinkit", "Instamart", "Zepto"],
    "Books": ["Amazon", "Flipkart"],
    "Toys": ["Amazon", "Flipkart", "Blinkit", "Instamart", "Zepto"],
    "Handbags": ["Amazon", "Flipkart", "Myntra", "Ajio"],
    "Grocery": ["Amazon", "Flipkart", "Blinkit", "Instamart", "Zepto", "Bigbasket"],
    "Personal Care": ["Amazon", "Flipkart", "Nykaa", "Blinkit", "Instamart", "Zepto", "Bigbasket"],
    "Household": ["Amazon", "Flipkart", "Blinkit", "Instamart", "Zepto", "Bigbasket"]
}

# Expanded Sellers
PLATFORM_SELLERS = {
    "Amazon": ["Appario Retail", "Cloudtail India", "Darshita Electronics", "Cocoblu Retail", "Amazon.in"],
    "Flipkart": ["RetailNet", "SuperComNet", "MPDS", "IndiFlashMart", "Flipkart"],
    "Blinkit": ["Blinkit Store", "Local Warehouse"],
    "Zepto": ["Zepto Dark Store", "Zepto Fresh"],
    "Instamart": ["Instamart Cloud Store"],
    "Bigbasket": ["Bigbasket Instant", "Fresho", "Bigbasket Hub", "Innovative Retail"],
    "Croma": ["Croma Retail"],
    "Reliance Digital": ["Reliance Digital"],
    "Myntra": ["Myntra Retail"],
    "Ajio": ["Ajio Retail"],
    "Nykaa": ["Nykaa Retail"],
    "Pepperfry": ["Pepperfry Studios"],
    "VegNonVeg": ["VegNonVeg"],
    "SuperKicks": ["SuperKicks"]
}

# 3. Platform & Seller Configuration
PLATFORM_CONFIG = {
    "Amazon": {
        "sellers": ["Appario Retail Private Ltd", "Cloudtail India", "Amazon.in", "Darshita Electronics", "Electro Saver"],
        "price_multiplier": 1.0,
        "trust_bias": 0.05
    },
    "Flipkart": {
        "sellers": ["RetailNet", "SuperComNet", "MPDS", "IndiFlashMart", "Trovo"],
        "price_multiplier": 0.97,
        "trust_bias": 0.0
    },
    "Instamart": {
        "sellers": ["Instamart Store", "Cloud Store"],
        "price_multiplier": 1.10, # Premium for speed
        "trust_bias": 0.02
    },
    "Blinkit": {
        "sellers": ["Blinkit Dark Store", "Local Hub"],
        "price_multiplier": 1.12, # Premium for speed
        "trust_bias": 0.02
    },
    "Bigbasket": {
        "sellers": ["Bigbasket Hub", "Innovative Retail"],
        "price_multiplier": 0.95, # Good for groceries
        "trust_bias": 0.03
    },
    "Zepto": {
        "sellers": ["Zepto Store", "Fast Points"],
        "price_multiplier": 1.10, # Premium for speed
        "trust_bias": 0.02
    },
    "Croma": { # New platform
        "sellers": ["Croma Retail"],
        "price_multiplier": 1.05,
        "trust_bias": 0.03
    },
    "Reliance Digital": { # New platform
        "sellers": ["Reliance Digital"],
        "price_multiplier": 1.04,
        "trust_bias": 0.03
    },
    "Myntra": { # New platform
        "sellers": ["Myntra Retail"],
        "price_multiplier": 0.98,
        "trust_bias": 0.01
    },
    "Ajio": { # New platform
        "sellers": ["Ajio Retail"],
        "price_multiplier": 0.99,
        "trust_bias": 0.01
    },
    "Nykaa": { # New platform
        "sellers": ["Nykaa Retail"],
        "price_multiplier": 1.02,
        "trust_bias": 0.02
    },
    "Pepperfry": { # New platform
        "sellers": ["Pepperfry Studios"],
        "price_multiplier": 1.08,
        "trust_bias": 0.04
    },
    "VegNonVeg": { 
        "sellers": ["VegNonVeg"],
        "price_multiplier": 1.05,
        "trust_bias": 0.05
    },
    "SuperKicks": { 
        "sellers": ["SuperKicks"],
        "price_multiplier": 1.05,
        "trust_bias": 0.05
    }
}

# 4. Create the data
data = []

# --- DISTRIBUTED WINNER LOGIC ---
# Goal: Ensure ~36-40 products "win" (best price/trust) on each platform.
# We will pre-assign a winner for each product to ensure fair distribution.
platform_win_counts = {p: 0 for p in PLATFORM_CONFIG.keys()}
target_wins_per_platform = len(REAL_PRODUCTS) // len(PLATFORM_SELLERS) # Approx target

# Helper to pick a balanced winner
def pick_winner(valid_platforms):
    # Filter valid platforms that are laggging behind in wins
    candidates = [p for p in valid_platforms if p in platform_win_counts]
    if not candidates: return valid_platforms[0] if valid_platforms else "Amazon"
    
    # Sort candidates by current win count (ascending) to favor those with fewer wins
    candidates.sort(key=lambda p: platform_win_counts[p])
    
    # Pick the one with least wins
    winner = candidates[0]
    platform_win_counts[winner] += 1
    return winner

# Pre-assign winners
for prod in REAL_PRODUCTS:
    valid_platforms = CATEGORY_PLATFORMS.get(prod['category'], ["Amazon", "Flipkart"])
    # Ensure valid_platforms actually exist in config
    valid_platforms = [p for p in valid_platforms if p in PLATFORM_CONFIG]
    if not valid_platforms: valid_platforms = ["Amazon"]
    
    prod['winner_platform'] = pick_winner(valid_platforms)

# Generate Data
print("Generating final data with AI analysis...")
count = 0
total_items = len(REAL_PRODUCTS) * 4 # Approx

for prod in REAL_PRODUCTS:
    base_price = prod.get('base_price', round(random.uniform(1500.0, 150000.0), 2))
    
    # Define valid platforms based on category using CATEGORY_PLATFORMS
    valid_platforms = CATEGORY_PLATFORMS.get(prod['category'], [])
    
    for platform_name in valid_platforms:
        if platform_name not in PLATFORM_CONFIG:
            continue
        
        config = PLATFORM_CONFIG[platform_name]
        is_winner = (platform_name == prod.get('winner_platform'))
        
        # --- PRICE LOGIC ---
        is_hero_item = ("asin" in prod) or ("flipkart_pid" in prod)
        if is_winner:
            price = float(base_price)
        else:
            price_multiplier = random.uniform(1.05, 1.15) # 5-15% more expensive
            price = round(base_price * price_multiplier, 2)
        
        if is_hero_item and platform_name in ["Amazon", "Flipkart"]:
             price = float(base_price) # Lock price for heroes

        # --- REAL AI SENTIMENT LOGIC ---
        # Pick a review text first, THEN analyze it.
        
        if is_winner:
            # Winners get positive reviews
            review_text = random.choice(POSITIVE_REVIEWS)
        else:
            # Losers get mixed/negative reviews
            # 70% chance of negative/neutral for non-winners
            if random.random() > 0.3:
                review_text = random.choice(NEGATIVE_REVIEWS + NEUTRAL_REVIEWS)
            else:
                # Occasional positive review for non-winner (competitor is also good)
                review_text = random.choice(POSITIVE_REVIEWS)

        # RUN AI: Get Score from Text
        # This is where the Abstract comes to life!
        trust_score = analyzer.get_sentiment_score(review_text)

        # Pick a seller
        if platform_name in PLATFORM_SELLERS:
            seller = random.choice(PLATFORM_SELLERS[platform_name])
        elif "sellers" in prod and prod["sellers"]:
            seller = random.choice(prod["sellers"])
        else:
            seller = random.choice(["Generic Seller A", "Generic Seller B"])

        data.append({
            "product_name": prod["name"],
            "category": prod["category"],
            "brand": prod["brand"],
            "seller_name": seller,
            "platform": platform_name,
            "asin": prod.get("asin") if platform_name == "Amazon" else None,
            "flipkart_pid": prod.get("flipkart_pid") if platform_name == "Flipkart" else None,
            "image_url": prod.get("image_url"),
            "review_text": review_text, # Real text
            "ratings": random.randint(4, 5) if trust_score > 0.8 else random.randint(1, 4), # Consistent with score
            "price_value": price,
            "shipping_speed_rating": round(random.uniform(0.6, 1.0), 2),
            "return_rate_percentage": round(random.uniform(0.5, 12.0), 2),
            "customer_service_rating": random.uniform(0.7, 0.9) if is_winner else random.uniform(0.4, 0.7),
            "llm_sentiment_score": round(trust_score, 4) # The Real AI Score
        })
        count += 1
        if count % 50 == 0:
            print(f"Processed {count} listings...")

# 5. SAVE THE DATA
df = pd.DataFrame(data)
df.to_csv("data/amazon_reviews.csv", index=False)
print("SUCCESS: data/amazon_reviews.csv has been created with REAL AI SENTIMENT SCORES!")