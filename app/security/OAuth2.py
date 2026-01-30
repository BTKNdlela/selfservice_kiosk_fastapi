from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer
from typing import Annotated
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError, DecodeError

from app.security.jwt_token import decode_access_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="user/login")

credential_exception = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Not authorized: Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"},
)

expired_credentials_exception = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Token expired. Please Log in again",
    headers={"WWW-Authenticate": "Bearer"},
)

def token_validation_exception(errordetails):
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=errordetails,
        headers={"WWW-Authenticate": "Bearer"},
    )

def user_is_authorized(token: Annotated[str, Depends(oauth2_scheme)]):
    try:
        payload = decode_access_token(token)
        loggedInUserID = payload.get("sub")
        if loggedInUserID is None:
            raise token_validation_exception("Not authorized: Could not validate credentials")
    except ExpiredSignatureError:
        raise token_validation_exception("The token has expired.")
    except DecodeError:
        raise token_validation_exception("Invalid token format or algorithm mismatch")
    except InvalidTokenError as e:
        raise token_validation_exception(f"Invalid token - {e}")
    except Exception as e:
        raise token_validation_exception(f"An unexpected error occurred - {e}")
    
    return True