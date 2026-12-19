from sqlalchemy.orm import Session
from src.user.dtos import UserSchema,LoginSchema
from src.user.models import UserModel
from fastapi import HTTPException
from pwdlib import PasswordHash
from src.user.utils.settings import settings
import jwt

password_hash=PasswordHash.recommended()

def get_password_hash(password):
     return password_hash.hash(password)

def verify_password(plain_password,hashed_password):
     return password_hash.verify(plain_password,hashed_password)

     




def register(body:UserSchema,db:Session):
    is_user=db.query(UserModel).filter(UserModel.username==body.username).first()
    if is_user:
        raise HTTPException(400,"username already exists")

    is_user=db.query(UserModel).filter(UserModel.email==body.email).first()

    if is_user:
            raise HTTPException(400,"Email address already exists")

    hash_password=get_password_hash(body.password)

    new_user=UserModel(name=body.name,username=body.username,hash_password=hash_password,email=body.email)

    db.add(new_user)

    db.commit()
    db.refresh(new_user)

    return new_user


def login_user(body:LoginSchema,db:Session):
     user=db.query(UserModel).filter(body.username==UserModel.username).first()

     if not user:
          return HTTPException(401,"unauthorized user")

     if not verify_password(body.password,user.hash_password):
          return HTTPException(401,"You entered wrong password")

     token=jwt.encode({"_id":user.id},settings.SECRET_KEY,settings.ALGORITHM)


     return token
     
            

     
          
     
     






    

    
    
   