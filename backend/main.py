from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, database, ranking_logic_backend
from typing import List, Optional

# Create Database Tables (Simple migration for now)
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Product Ranking API")

@app.get("/")
def read_root():
    return {"message": "Product Ranking API is running"}

@app.get("/search")
def search_products(query: str, db: Session = Depends(database.get_db)):
    """
    Search for products by name and return ranked seller listings.
    """
    # 1. Find products matching the query
    products = db.query(models.Product).filter(models.Product.name.contains(query)).all()
    
    if not products:
        return {"results": []}

    results = []
    for product in products:
        # Get all listings for this product
        listings = db.query(models.ProductListing).filter(models.ProductListing.product_id == product.id).all()
        
        # Convert to list of dicts for ranking logic
        listing_data = []
        for lst in listings:
            seller_name = lst.seller.name
            listing_data.append({
                "seller_name": seller_name,
                "price": lst.price,
                "ratings": lst.ratings,
                "shipping_speed": lst.shipping_speed,
                "customer_service": lst.customer_service,
                "sentiment_score": lst.sentiment_score
            })
        
        # Apply Ranking Logic
        ranked_listings = ranking_logic_backend.rank_sellers(listing_data)
        
        results.append({
            "product_name": product.name,
            "category": product.category,
            "rankings": ranked_listings
        })
        
    return {"results": results}

@app.get("/user")
def get_user(db: Session = Depends(database.get_db)):
    # For demo purposes, just return the first user
    user = db.query(models.User).first()
    if not user:
        return {"error": "No user found"}
    return {
        "name": user.name,
        "email": user.email,
        "coins": user.coins
    }

@app.get("/orders")
def get_orders(db: Session = Depends(database.get_db)):
    user = db.query(models.User).first()
    if not user:
        return []
        
    orders = db.query(models.Order).filter(models.Order.user_id == user.id).all()
    return [{
        "product": o.product_name,
        "seller": o.seller_name,
        "price": o.price,
        "status": o.status,
        "date": o.date
    } for o in orders]
