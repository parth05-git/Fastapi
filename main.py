from fastapi import FastAPI
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = 5
    

#fastapi automatically converts it into json
@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/")
def get_posts():
    return {"data": "this is me"}

#how to extract data
@app.post("/create")
def create_posts(post : Post):
    print("--------------")
    print(f"title : {post.title}")
    print(post.dict())
    print("--------------")
    return {"message": f"post created successfully {post}"}

@app.post("/test")
def test():
    return {"message": "post created successfully"}
    