from typing import List
from fastapi import HTTPException, status, Response, Depends , APIRouter
from ..schemas import PostCreate, Post, PostGet
from .. import models
from ..database import get_db
from sqlalchemy.orm import Session

router = APIRouter(
    prefix="/posts",
    tags=['Posts']
)

#get posts
@router.get("/",response_model=List[PostGet])
def get_posts(db: Session = Depends(get_db)):
    #cursor.execute(""" SELECT * FROM posts """)
    #posts = cursor.fetchall() 
    posts = posts = db.query(models.Post).all()
    return posts

#get posts by id {id} -> path parameter
@router.get("/{id}", response_model=PostGet)
def get_post_id(id : int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    print(post)
    if post is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post {id} not found")
    return post    
    """x = next((p for p in mypost if p.id == id), None)
    return x"""

#send posts
@router.post("/", status_code=status.HTTP_201_CREATED, response_model=Post)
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
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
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
