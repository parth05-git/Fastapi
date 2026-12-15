import datetime
from pydantic import BaseModel, EmailStr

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
    
class UserLogin(UserCreate):
    pass    

    
#class UpdatePost(BaseModel):
#    published: bool