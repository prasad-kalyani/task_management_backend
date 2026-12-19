from pydantic import BaseModel



class CreateUserDto(BaseModel):
    name:str
    username:str
    password:str
    email:str

class UserResponseDto(BaseModel):
    id:int
    name:str
    username:str
    email:str

class UserLoginDto(BaseModel):
    username:str
    password:str
