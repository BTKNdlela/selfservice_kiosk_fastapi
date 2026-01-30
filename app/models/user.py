from sqlalchemy import Column, Integer, String, DECIMAL
from pydantic import BaseModel
from decimal import Decimal

from app.database.connection import Base


class User(Base):
    __tablename__ = "Users"

    UserID = Column(Integer, primary_key=True, index=True)
    FirstName = Column(String, index=True)
    LastName = Column(String, index=True)
    Address = Column(String, index=True)
    Email = Column(String, index=True)
    Password = Column(String, index=True)
    Balance = Column(DECIMAL, index=True)
    UserTypeID = Column(Integer,index=True)


class UpdateUser(BaseModel):
    FirstName: str
    LastName: str
    Address: str
    Email: str
    UserTypeID: int

class UpdateBalance(BaseModel):
    UserID: int
    Balance: Decimal

class RegisterUser(BaseModel):
    FirstName: str
    LastName: str
    Address: str
    Email: str
    Password: str
    UserTypeID: int = 2

class LoginUser(BaseModel):
    Email: str
    Password: str

class UserOut(BaseModel):
    UserID: int
    FirstName: str
    LastName: str
    Address: str
    Email: str
    Balance: Decimal
    UserTypeID: int


