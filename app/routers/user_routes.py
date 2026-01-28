from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session

from app.models.user import User, UpdateUser, UpdateBalance
from app.database.connection import get_DatabaseConnectionSession 


router = APIRouter(
    prefix="/users"
)

@router.get("/")
async def get_users(db = Depends(get_DatabaseConnectionSession)):
    user = db.query(User).all()
    if user is None:
        raise HTTPException(status_code=404, detail="No users empty")
    return user


@router.get("/{user_id}")
async def get_user(user_id:int, db = Depends(get_DatabaseConnectionSession)):
    product = db.query(User).filter(User.UserID == user_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID: {user_id} does not exist"
        )
    return product

@router.put("/update/{user_id}")
async def update_user(user_id: int, user : UpdateUser, db = Depends(get_DatabaseConnectionSession)):
    db_user = db.query(User).filter(User.UserID == user_id).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    update_data = user.model_dump(exclude_unset=True) # use model_dump for pydantic v2
    for key, value in update_data.items():
        setattr(db_user, key, value)

    
    # Commit and refresh
    #db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user

@router.put("/updatebalance")
async def update_balance(updateUserBalance: UpdateBalance, db = Depends(get_DatabaseConnectionSession)):
    db_user = db.query(User).filter(User.UserID == updateUserBalance.UserID).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    update_data = updateUserBalance.model_dump() # use model_dump for pydantic v2.
    for key,value in update_data.items():
        setattr(db_user, key, value)

    #Commit and refresh
    db.commit()
    db.refresh(db_user)