from fastapi import FastAPI
from . import models
from .database import engine
from .routers import post, user, authentication

#syntax
models.Base.metadata.create_all(bind=engine)
app = FastAPI()    
    
#pydantic model used by server for req/res it's responsible for how req/res looks like
#fastapi automatically converts it into json
#root directory

app.include_router(post.router)
app.include_router(user.router)
app.include_router(authentication.router)

@app.get("/")
def read_root():
    return {"message": "Hello World"}

    

    
        
    
   
    
    
    
    