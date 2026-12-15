from fastapi import APIRouter, HTTPException, status, Depends
from .. import models
from ..database import get_db
from sqlalchemy.orm import Session
from .. import schemas
from ..utils import hash

router = APIRouter(
    prefix="/users",
    tags=['Users']
)

@router.get("/{id}",response_model=schemas.UserOut)
def get_user(id:int,db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    if user is not None :
        return user
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        
@router.post("/",status_code=status.HTTP_201_CREATED, response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate , db: Session = Depends(get_db)):
    #hash password
    user.password = hash(user.password)
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
    