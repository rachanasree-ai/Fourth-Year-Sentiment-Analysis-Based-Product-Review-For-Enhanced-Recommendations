from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text
from sqlalchemy.orm import relationship
from .database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), index=True)
    category = Column(String(100))
    brand = Column(String(100))
    
    # Relationship to listings (same product sold by multiple sellers)
    listings = relationship("ProductListing", back_populates="product")

class Seller(Base):
    __tablename__ = "sellers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, index=True)
    
    listings = relationship("ProductListing", back_populates="seller")

class ProductListing(Base):
    __tablename__ = "product_listings"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    seller_id = Column(Integer, ForeignKey("sellers.id"))
    
    price = Column(Float)
    ratings = Column(Float) # Average star rating
    shipping_speed = Column(Float) # Authorized rating 0-1
    customer_service = Column(Float) # Authorized rating 0-1
    sentiment_score = Column(Float) # Pre-computed or avg LLM score

    review_text = Column(Text, nullable=True) # Sample review for display

    product = relationship("Product", back_populates="listings")
    seller = relationship("Seller", back_populates="listings")

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255))
    email = Column(String(255), unique=True, index=True)
    coins = Column(Integer, default=0)
    
    orders = relationship("Order", back_populates="user")

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    product_name = Column(String(255))
    seller_name = Column(String(255))
    price = Column(Float)
    status = Column(String(50)) # Delivered, In Transit, Returned
    date = Column(String(50))
    
    user = relationship("User", back_populates="orders")
