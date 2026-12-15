from typing import List
from warnings import deprecated
from fastapi import FastAPI, HTTPException, status, Response, Depends
from .schemas import PostBase, PostCreate , Post, PostGet, UserOut
#import psycopg2
#from psycopg2.extras import RealDictCursor
from . import models
from .database import engine, get_db
from sqlalchemy.orm import Session
from app import schemas
from . utils import hash
#syntax
models.Base.metadata.create_all(bind=engine)

app = FastAPI()  

"""try:
    conn = psycopg2.connect(host='localhost',database='fastapi',user='postgres',password='Parth@567',cursor_factory=RealDictCursor)
    cursor = conn.cursor()
    print("Connection Successful ✅")
except :
    print("Connection failed ❌")
finally :
    print("Operation performed")    """     
    
#pydantic model used by server for req/res it's responsible for how req/res looks like
#fastapi automatically converts it into json
#root directory
@app.get("/")
def read_root():
    return {"message": "Hello World"}

#get posts
@app.get("/posts",response_model=List[PostGet])
def get_posts(db: Session = Depends(get_db)):
    #cursor.execute(""" SELECT * FROM posts """)
    #posts = cursor.fetchall() 
    posts = posts = db.query(models.Post).all()
    return posts

#get posts by id {id} -> path parameter
@app.get("/post/{id}", response_model=PostGet)
def get_post_id(id : int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    print(post)
    if post is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post {id} not found")
    return post    
    """x = next((p for p in mypost if p.id == id), None)
    
    return x"""

#send posts
@app.post("/posts", status_code=status.HTTP_201_CREATED, response_model=Post)
def create_posts(post : PostCreate, db: Session = Depends(get_db)):
    #cursor.execute(""" INSERT into posts (title, content, published) VALUES (%s, %s, %s) RETURNING * """, (post.title, post.content, post.published))
    #conn.commit()
    #new_post = cursor.fetchone()
    new_post = models.Post(**post.dict())
    #db.add()-> creates a new entry in the table
    db.add(new_post)
    #db.commit()-> saves the table 
    db.commit()
    #db.refresh()-> makes a query again so that we can see updated results
    db.refresh(new_post)
    return new_post

#delete post
@app.delete("/post/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id : int, db: Session = Depends(get_db)):
    #cursor.execute("""DELETE FROM posts WHERE id = (%s) RETURNING * """, (id,))
    #x = cursor.fetchone()
    post = db.query(models.Post).filter(models.Post.id == id).first()
    print(post)
    if post is not None :
        #conn.commit()
        db.delete(post)
        db.commit()
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    else :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post {id} not found")  
    
@app.get("/users/{id}",response_model=schemas.UserOut)
def get_user(id:int,db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    if user is not None :
        return user
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        
    

@app.post("/users",status_code=status.HTTP_201_CREATED, response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate , db: Session = Depends(get_db)):
    #hash password
    user.password = hash(user.password)
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
    
    
        
    
   
    
    
    
    