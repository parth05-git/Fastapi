from fastapi import FastAPI, HTTPException, status, Response, Depends
from pydantic import BaseModel
from typing import Optional
import psycopg2
from psycopg2.extras import RealDictCursor
from . import models
from .database import engine, get_db
from sqlalchemy.orm import Session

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
    

class Post(BaseModel):
    id: Optional[int] = None
    title: str
    content: str
    published: bool = False

#fastapi automatically converts it into json
#root directory
@app.get("/")
def read_root():
    return {"message": "Hello World"}

#get posts
@app.get("/get")
def get_posts(db: Session = Depends(get_db)):
    #cursor.execute(""" SELECT * FROM posts """)
    #posts = cursor.fetchall() 
    posts = posts = db.query(models.Post).all()
    return posts

#get posts by id {id} -> path parameter
@app.get("/get/{id}")
def get_post_id(id : int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    print(post)
    if post is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post {id} not found")
    return post    
    """x = next((p for p in mypost if p.id == id), None)
    
    return x"""

#send posts
@app.post("/create")
def create_posts(post : Post, db: Session = Depends(get_db)):
    #cursor.execute(""" INSERT into posts (title, content, published) VALUES (%s, %s, %s) RETURNING * """, (post.title, post.content, post.published))
    #conn.commit()
    #new_post = cursor.fetchone()
    new_post = models.Post(title=post.title,content=post.content,published=post.published)
    #db.add()-> creates a new entry in the table
    db.add(new_post)
    #db.commit()-> saves the table 
    db.commit()
    #db.refresh()-> makes a query again so that we can see updated results
    db.refresh(new_post)
    return {"data" : new_post}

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
    
   
    
    
    
    