from pydantic import BaseModel, EmailStr

## For New User
class UserCreate(BaseModel):
    username : str
    email : EmailStr
    password : str
    role : str

## For Existing USer
class UserLogin(BaseModel):
    username : str
    password : str    