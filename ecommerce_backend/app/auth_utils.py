from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app import models
from app.database import get_db

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Dummy implementation — replace with actual JWT verification
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    # Simulate token decoding and user lookup
    user = db.query(models.User).filter(models.User.id == 1).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user
