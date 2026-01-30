from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from typing import Annotated
import jwt

from app.models.user import User, UpdateUser, UpdateBalance, RegisterUser, LoginUser, UserOut
from app.database.connection import get_DatabaseConnectionSession
from app.security.password_hash  import hash_user_password,verfiy_password
from app.security.jwt_token import login_access_token, decode_access_token
from app.security.OAuth2 import oauth2_scheme, user_is_authorized, credential_exception


router = APIRouter(
    prefix="/users"
)

@router.get("/")
async def get_users(token: Annotated[str, Depends(oauth2_scheme)],db = Depends(get_DatabaseConnectionSession)):
    is_user_authorized = user_is_authorized(token)
    if not  is_user_authorized:
        raise credential_exception
    
    user = db.query(User).all()
    if user is None:
        raise HTTPException(status_code=404, detail="No users empty")
    return user


@router.get("/{user_id}")
async def get_user(token: Annotated[str, Depends(oauth2_scheme)], user_id:int, db = Depends(get_DatabaseConnectionSession)):
    is_user_authorized = user_is_authorized(token)
    if not  is_user_authorized:
        raise credential_exception
    
    product = db.query(User).filter(User.UserID == user_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID: {user_id} does not exist"
        )
    return product

@router.put("/update/{user_id}")
async def update_user(user_id: int, user : UpdateUser, token: Annotated[str, Depends(oauth2_scheme)], db = Depends(get_DatabaseConnectionSession)):
    is_user_authorized = user_is_authorized(token)
    if not  is_user_authorized:
        raise credential_exception

    db_user = db.query(User).filter(User.UserID == user_id).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    update_data = user.model_dump(exclude_unset=True) # use model_dump for pydantic v2
    for key, value in update_data.items():
        setattr(db_user, key, value)

    
    #Commit and refresh
    #db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user

@router.put("/updatebalance")
async def update_balance(token: Annotated[str, Depends(oauth2_scheme)], updateUserBalance: UpdateBalance, db = Depends(get_DatabaseConnectionSession)):
    is_user_authorized = user_is_authorized(token)
    if not  is_user_authorized:
        raise credential_exception
    
    db_user = db.query(User).filter(User.UserID == updateUserBalance.UserID).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    update_data = updateUserBalance.model_dump() # use model_dump for pydantic v2.
    for key,value in update_data.items():
        setattr(db_user, key, value)

    #Commit and refresh
    db.commit()
    db.refresh(db_user)

@router.post("/register", response_model=UserOut)
async def register_user(user: RegisterUser, db = Depends(get_DatabaseConnectionSession)):
    db_user_email = db.query(User).filter(User.Email == user.Email).first()

    if db_user_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User email already exists"
        )
    
    new_user = User (
        FirstName = user.FirstName,
        LastName = user.LastName,
        Address = user.Address,
        Email = user.Email,
        Password = hash_user_password(user.Password),
        Balance = 0.00,
        UserTypeID = user.UserTypeID
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.post("/login")
def login_user(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db = Depends(get_DatabaseConnectionSession)):
    db_user = db.query(User).filter(User.Email == form_data.username).first()

    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    if not verfiy_password(form_data.password, db_user.Password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    access_token = login_access_token(db_user)
    return access_token
