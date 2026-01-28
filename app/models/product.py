from sqlalchemy import Column, Integer, String, DECIMAL
from pydantic import BaseModel
from decimal import Decimal

from app.database.connection import Base

class Product(Base):
    __tablename__ = "Products"
    __table_args__ = {'implicit_returning': False}
    
    ProductID = Column(Integer, primary_key=True, index=True)
    ProductName = Column(String, index=True)
    ProductDescription = Column(String, index=True)
    Price = Column(DECIMAL, index=True)
    ProductCategoryID = Column(Integer, index=True)
    Image = Column(String, index=True)
    Quantity = Column(Integer, index=True)
    Available = Column(Integer, index=True)


class AddProduct(BaseModel):
    ProductName: str
    ProductDescription: str
    Price: Decimal
    ProductCategoryID: int
    Image: str
    Quantity: int
    Available: bool

class UpdateProduct(BaseModel):
    ProductName: str
    ProductDescription: str
    Price: Decimal
    ProductCategoryID: int
    Image: str
    Quantity: int
    Available: bool


class ProductOut(BaseModel):
    ProductName: str
    ProductDescription: str
    Price: Decimal
    ProductCategoryID: int
    Image: str
    Quantity: int
    Available: bool

    class Config:
        orm_mode = True