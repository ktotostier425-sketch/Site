from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models import Product
from ..schemas import ProductResponse, ProductBase

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("/", response_model=List[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    # If empty, add dummy products
    products = db.query(Product).all()
    if not products:
        dummy_data = [
            Product(name="Premium Carbon Rod", description="Lightweight carbon fishing rod for pros.", price=129.99, image_url="/static/img/rod1.jpg", category="Rods"),
            Product(name="Spinning Reel 4000", description="Smooth drag system, 10 bearings.", price=89.50, image_url="/static/img/reel1.jpg", category="Reels"),
            Product(name="Baitcasting Reel Pro", description="High-speed baitcaster for precision.", price=149.99, image_url="/static/img/reel2.jpg", category="Reels"),
            Product(name="All-Weather Tackle Box", description="Waterproof, customizable compartments.", price=45.00, image_url="/static/img/box1.jpg", category="Accessories")
        ]
        db.add_all(dummy_data)
        db.commit()
        products = db.query(Product).all()
    return products

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
