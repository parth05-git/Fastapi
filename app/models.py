from pydoc import text

from .database import Base
from sqlalchemy import Column, Integer, String, Boolean, Text, false, False_
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text

#define model for post

class Post(Base):
    __tablename__ = "posts"
    
    id = Column(Integer, primary_key=True, nullable=False)
    title = Column(String,nullable=False)
    content = Column(String,nullable=False)
    published = Column(Boolean, server_default=false(), nullable=False)
    timestamp = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))