from pydantic import BaseModel, ConfigDict, EmailStr, Field
from datetime import datetime
from typing import Optional, Annotated

"""

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    #isvalid: bool = False
    #rating: Optional[int] = None

class CreatePost(BaseModel):
    title: str
    content: str
    published: bool = True

class UpdatePost(BaseModel):
    title: str
    content: str
    published: bool


class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True


"""
class UserBase(BaseModel):
    name: str
    username: str
    email: EmailStr
    

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True)


class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class PostCreate(PostBase):
    pass

# updating and creating is same

class PostResponse(PostBase):
    created_at: datetime
    user_id: int
    owner: UserResponse
    #class Config:
        #orm_mode = True

    model_config = ConfigDict(
        from_attributes=True) # v2 pydantic

class PostOut(BaseModel):
    Post: PostResponse
    vote: int

    model_config = ConfigDict(from_attributes=True)



class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: int | None = None


class Vote(BaseModel):
    post_id: int
    dir: Annotated[int, Field(ge=0, le=1)]

# dir is direction of vote 0 for downvote and 1 for upvote