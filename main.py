from fastapi import FastAPI, HTTPException, status, Response
from pydantic import BaseModel
from typing import Optional
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI()

try:
    conn = psycopg2.connect(host='localhost',database='fastapi',user='postgres',password='Parth@567',cursor_factory=RealDictCursor)
    cursor = conn.cursor()
    print("Connection Successful ✅")
except :
    print("Connection failed ❌")
finally :
    print("Operation performed")        
    

class Post(BaseModel):
    title: str
    content: str
    published: bool = False
    id: Optional[int] = None

mypost: list[Post] = []

#fastapi automatically converts it into json
#root directory
@app.get("/")
def read_root():
    return {"message": "Hello World"}

#get posts
@app.get("/get")
def get_posts():
    cursor.execute(""" SELECT * FROM posts """)
    posts = cursor.fetchall()
    return posts

#get posts by id {id} -> path parameter
@app.get("/get/{id}")
def get_post_id(id : int):
    x = next((p for p in mypost if p.id == id), None)
    if x is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post {id} not found")
    return x

#send posts
@app.post("/create")
def create_posts(post : Post):
    cursor.execute(""" INSERT into posts (title, content, published) VALUES (%s, %s, %s) RETURNING * """, (post.title, post.content, post.published))
    conn.commit()
    new_post = cursor.fetchone()
    return {"data" : new_post}

#delete post
@app.delete("/post/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id : int):
    cursor.execute("""DELETE FROM posts WHERE id = (%s) RETURNING * """, (id,))
    x = cursor.fetchone()
    print(type(x))
    if x is not None :
        conn.commit()
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    else :
        raise HTTPException(status_code=status.HTTP_204_NO_CONTENT, detail=f"Post {id} not found")  
    
   
    
    
    
    