from datetime import timedelta, datetime, timezone
import jwt

from app.models.user import UserOut

SECRET_KEY = "14f2efc0bcc40781a247f9369b905b24cc39348801a2ca048b1e75579026d089"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def decode_access_token(token):
    return jwt.decode(token, SECRET_KEY,algorithms=ALGORITHM)


def login_access_token(user: UserOut):
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    user_details = {
        "sub": str(user.UserID), 
        "email": user.Email,
        "userRole": user.UserTypeID,
        "exp": datetime.utcnow() + timedelta(minutes=30)
       
    }
    access_token = create_access_token(
        data=user_details,
        expires_delta=access_token_expires
    )

    return {"access_token": access_token, "token_type": "bearer" }
