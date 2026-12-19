from sqlalchemy import Column,Integer,String,DateTime,Boolean

from src.user.utils.db import Base



class UserModel(Base):
    __tablename__="UserTable"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    username=Column(String,nullable=False)
    hash_password=Column(String,nullable=False)
    email=Column(String)
    

    