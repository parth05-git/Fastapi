from typing import cast

from ..utils import verify_password
from fastapi import APIRouter, Depends, HTTPException, status
from app.database import get_db
from sqlalchemy.orm import Session
from ..models import User
from ..schemas import UserLogin

router = APIRouter(tags=["Auth"])

@router.post("/login")

def login(user_cred : UserLogin, db: Session = Depends(get_db)):    
    user = db.query(User).filter(User.email == user_cred.email).first()
    
    if user is None :
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid email")
    #user_cred.password -> plain password
    #user.password -> hashed password
    if not verify_password(user_cred.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid password")

    return {"message": "Login successful"}
        