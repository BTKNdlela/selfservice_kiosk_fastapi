from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.models.product import Product, AddProduct, UpdateProduct, ProductOut
from app.database.connection import get_DatabaseConnectionSession

router = APIRouter(
    prefix="/products"
)

@router.get("/")
async def get_products(db = Depends(get_DatabaseConnectionSession)):
    user = db.query(Product).all()
    if user is None:
        raise HTTPException(status_code=404, detail="No users empty")
    return user

@router.get("/{product_id}")
async def get_product(product_id:int, db = Depends(get_DatabaseConnectionSession)):
    product = db.query(Product).filter(Product.ProductID == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID: {product_id} does not exist"
        )
    return product

@router.post("/addproduct", response_model=ProductOut)
async def add_product(product: AddProduct, db = Depends(get_DatabaseConnectionSession)):
    db_product_name = db.query(Product).filter(Product.ProductName == product.ProductName).first()

    if db_product_name:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Product name already exists"
        )
    
    new_product = Product (
        ProductName=product.ProductName,
        ProductDescription=product.ProductDescription, 
        Price=product.Price,
        ProductCategoryID=product.ProductCategoryID,
        Image=product.Image,
        Quantity=product.Quantity,
        Available=product.Available
    )
    
    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product

@router.put("/update/{product_id}")
async def update_product(product_id:int, product: UpdateProduct, db = Depends(get_DatabaseConnectionSession)):
    db_product = db.query(Product).filter(Product.ProductID == product_id).first()
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product Not Found")
    
    update_data = product.model_dump(exclude_unset=True)  # use model_dump for pydantic v2. Always set exclude_unset=True
    for key,value in update_data.items():
        setattr(db_product, key, value)

    # Commit and refresh
    db.commit()
    db.refresh(db_product)

    return db_product

@router.delete("/delete/{product_id}")
async def delete_product(product_id: int, db = Depends(get_DatabaseConnectionSession)):
    db_product = db.query(Product).filter(Product.ProductID == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db.delete(db_product)
    db.commit()
    return { "message": f"Product {product_id} deleted" }
