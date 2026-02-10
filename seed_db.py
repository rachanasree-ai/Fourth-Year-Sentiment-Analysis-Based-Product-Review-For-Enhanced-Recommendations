import pandas as pd
import random
from sqlalchemy.orm import Session
from backend import models, database

# 1. Generate Data (Using logic from generate_final_data.py)
print("Generating mock data...")

categories = {
    "Smartphones": ["Galaxy S24 Ultra", "iPhone 15 Pro", "Pixel 8 Pro", "OnePlus 12"],
    "TVs": ["OLED 4K Smart TV", "QLED 8K Display", "Crystal UHD 4K"],
    "Laptops": ["MacBook Air M3", "Dell XPS 15", "Rog Zephyrus G14", "ThinkPad X1 Carbon"],
    "Audio": ["NoiseCancelling Headphones 700", "AirPods Pro 2", "Sonos Portable Speaker"],
    "Smart Watches": ["Apple Watch Series 9", "Galaxy Watch 6", "Garmin Fenix 7"],
    "Cameras": ["Sony Alpha a7 IV", "Canon EOS R6", "GoPro Hero 12"],
    "Gaming": ["PlayStation 5 Slim", "Xbox Series X", "Nintendo Switch OLED"],
    "Kitchen": ["Ninja Air Fryer", "Breville Barista Express", "Vitamix Blender"],
    "Furniture": ["Herman Miller Aeron", "Standing Desk Pro", "Lovesac Sactional"],
    "Clothes": ["Cotton Slim Fit T-Shirt", "Denim Skinny Jeans", "Casual Summer Hoodie"],
    "Skin Care": ["Hydrating Face Wash", "Vitamin C Serum", "SPF 50 Sunscreen"],
    "Books": ["Atomic Habits", "The Psychology of Money", "Project Hail Mary"],
    "Toys": ["LEGO Star Wars Set", "DJI Mini Drone", "Catan Board Game"]
}

# Specific Mappings
category_brands = {
    "Smartphones": ["Samsung", "Apple", "Google", "OnePlus", "Xiaomi", "Motorola"],
    "TVs": ["Samsung", "LG", "Sony", "TCL", "Hisense", "Vizio"],
    "Laptops": ["Apple", "Dell", "ASUS", "Lenovo", "HP", "Acer", "MSI"],
    "Audio": ["Bose", "Sony", "JBL", "Sennheiser", "Beats", "Anker"],
    "Smart Watches": ["Apple", "Samsung", "Garmin", "Fitbit", "Amazfit"],
    "Cameras": ["Sony", "Canon", "Nikon", "Fujifilm", "GoPro", "Panasonic"],
    "Gaming": ["Sony", "Microsoft", "Nintendo", "Valve", "Logitech", "Razer"],
    "Kitchen": ["Ninja", "Breville", "KitchenAid", "Cuisinart", "Instant Pot", "Philips"],
    "Furniture": ["Herman Miller", "IKEA", "Ashley", "Steelcase", "West Elm"],
    "Clothes": ["Nike", "Adidas", "Zara", "H&M", "Levi's", "Uniqlo", "Gucci"],
    "Skin Care": ["CeraVe", "Neutrogena", "La Roche-Posay", "The Ordinary", "Cetaphil"],
    "Books": ["Penguin", "HarperCollins", "Simon & Schuster", "Random House", "O'Reilly"],
    "Toys": ["LEGO", "Mattel", "Hasbro", "Bandai", "Funko", "DJI"]
}

category_sellers = {
    "Smartphones": ["TechWorld", "Mobile Galaxy", "Best Phone Deals", "Official Store"],
    "TVs": ["Vision Plus", "Home Cinema Hub", "Electro MegaStore"],
    "Laptops": ["Laptop Station", "CompUniverse", "Silicon Valley Goods"],
    "Audio": ["Audiophile Heaven", "Sound City", "Music Matters"],
    "Smart Watches": ["Wearable Tech", "Time & Tech", "Fitness Gear Pro"],
    "Cameras": ["Camera Corner", "ShutterBug", "Lens Masters"],
    "Gaming": ["Gamer's Paradise", "Console King", "Play Zone"],
    "Kitchen": ["Chef's Choice", "Home & Cook", "Kitchen Essentials"],
    "Furniture": ["Comfort Living", "Modern Home", "Office Depot"],
    "Clothes": ["Fashion Forward", "Trendy Threads", "Urban Outfitters"],
    "Skin Care": ["Glow Up", "DermaCare", "Beauty Pure"],
    "Books": ["Bookworm Haven", "Literary Lounge", "Reader's Digest"],
    "Toys": ["Toy Kingdom", "Kids Corner", "Playtime Palace"]
}

# Create DB Session
db = database.SessionLocal()

try:
    # Clear existing data
    db.query(models.Order).delete()
    db.query(models.ProductListing).delete()
    db.query(models.Product).delete()
    db.query(models.Seller).delete()
    db.query(models.User).delete()
    db.commit()
    print("Cleared existing data.")

    # Create Sellers (Collect all unique sellers from map)
    unique_sellers = set()
    for s_list in category_sellers.values():
        for s in s_list:
            unique_sellers.add(s)
    
    # Just in case, add a generic one
    unique_sellers.add("General Store")

    seller_objs = {}
    for s_name in unique_sellers:
        seller = models.Seller(name=s_name)
        db.add(seller)
        db.commit()
        db.refresh(seller)
        seller_objs[s_name] = seller
    
    print("Sellers created.")

    # Create Products & Listings
    NUM_ROWS = 1000
    
    # Pre-generate some products to ensure consistency
    products_map = {} # name -> product_obj
    seen_combinations = set()
    
    count = 0
    attempts = 0
    
    while count < NUM_ROWS and attempts < NUM_ROWS * 5:
        attempts += 1
        cat = random.choice(list(categories.keys()))
        base_name = random.choice(categories[cat])
        
        # Pick category-specific brand
        brand_list = category_brands.get(cat, ["Generic"])
        brand = random.choice(brand_list)
        
        p_name = f"{brand} {base_name}"
        
        # Pick category-specific Seller
        seller_list = category_sellers.get(cat, ["General Store"])
        s_name = random.choice(seller_list)
        
        # Check Uniqueness
        if (p_name, s_name) in seen_combinations:
            continue
            
        seen_combinations.add((p_name, s_name))
        count += 1
        
        # Get or Create Product
        if p_name not in products_map:
            product = models.Product(name=p_name, category=cat, brand=brand)
            db.add(product)
            db.commit()
            db.refresh(product)
            products_map[p_name] = product
        
        product_obj = products_map[p_name]
        seller_obj = seller_objs[s_name]
        
        is_positive = random.random() > 0.3
        
        # Create Listing
        listing = models.ProductListing(
            product_id=product_obj.id,
            seller_id=seller_obj.id,
            price=round(random.uniform(15.0, 1500.0), 2),
            ratings=random.randint(4, 5) if is_positive else random.randint(1, 3),
            shipping_speed=round(random.uniform(0.6, 1.0), 2),
            customer_service=round(random.uniform(0.7, 1.0), 2),
            sentiment_score=round(random.uniform(0.7, 1.0), 2) if is_positive else round(random.uniform(0.1, 0.4), 2),
            review_text="Great quality!" if is_positive else "Not satisfied."
        )
        db.add(listing)

    db.commit()

    # Create Default User for Flash.co Demo
    user = models.User(
        name="Rach", 
        email="rachanasreemdr@gmail.com", 
        coins=1250
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    print(f"User created: {user.email}")

    # Create Mock Orders
    order_statuses = ["Delivered", "In Transit", "Processing", "Returned"]
    
    for _ in range(12):
        # Pick random category
        cat = random.choice(list(categories.keys()))
        # Pick valid brand/seller for this category
        brand = random.choice(category_brands.get(cat, ["Generic"]))
        p_name = f"{brand} {random.choice(categories[cat])}"
        
        seller_list = category_sellers.get(cat, ["General Store"])
        s_name = random.choice(seller_list)
        
        order = models.Order(
            user_id=user.id,
            product_name=p_name,
            seller_name=s_name,
            price=round(random.uniform(20.0, 500.0), 2),
            status=random.choice(order_statuses),
            date=f"2024-0{random.randint(1,5)}-{random.randint(10,28)}"
        )
        db.add(order)
    
    db.commit()
    print("SUCCESS: Database seeded with 1000 listings and 10+ mock orders!")

except Exception as e:
    print(f"Error: {e}")
    db.rollback()
finally:
    db.close()
