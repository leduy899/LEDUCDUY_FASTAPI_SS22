from database import Base
from sqlalchemy import Column, Integer, String, Boolean

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    username = Column(String(50), unique=True, index=True)
    password = Column(String(255)) 
    role = Column(String(20), default="user")
    is_active = Column(Boolean, default=True)

class Resource(Base):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    title = Column(String(255), index=True)
    description = Column(String(1000))
    url = Column(String(500))
    is_published = Column(Boolean, default=False)
    created_by = Column(String(50))