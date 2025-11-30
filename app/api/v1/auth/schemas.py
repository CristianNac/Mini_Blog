

from typing import Literal, Optional
from pydantic import BaseModel, ConfigDict, Field

Role = Literal["user","editor","admin"]

class UserBase(BaseModel):
    email:str
    full_name:Optional[str] = None
    model_config = ConfigDict(from_attributes=True)

class UserPublic(UserBase):
    id:int
    role: Role
    is_active: bool

class UserCreate(BaseModel):
    email:str
    password:str = Field(min_length=6, max_length=72)
    full_name: Optional[str] = None

class UserLogin(BaseModel):
    email:str 
    password:str

class TokenResponse(BaseModel):
    access_token:str
    token_type:str = 'bearer'
    user:UserPublic

class RoleUpdate(BaseModel):
    role:Role

class TokenData(BaseModel):
    sub: str 
    username: str

