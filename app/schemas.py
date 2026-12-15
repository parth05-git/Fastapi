import datetime
import email
import email_validator
from pydantic import BaseModel, EmailStr
from typing import Optional

from app.database import Base

class Post(BaseModel):
    title:str
    content: str
    published: bool
    
    class Config:
        from_attributes = True

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class PostCreate(PostBase):
    pass

class PostGet(Post):
    id:int
    timestamp: datetime.datetime
    
class UserCreate(BaseModel):
    email:EmailStr
    password:str  
    
class UserOut(BaseModel):
    id:int
    email:EmailStr
    created_at: datetime.datetime

    
#class UpdatePost(BaseModel):
#    published: bool