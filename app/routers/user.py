from fastapi import FastAPI,Depends,HTTPException,status,Response,APIRouter
from .. import models,utils
from ..schema import UserCreate,UserResponse
from ..database import get_db
from sqlalchemy.orm import Session

""" For User"""
router = APIRouter(
    prefix="/users",
    tags=["users"]  
)

@router.get('/',status_code=status.HTTP_200_OK,response_model=list[UserResponse])
def all_users(db:Session = Depends(get_db)):
    users = db.query(models.User).all()
    return users

@router.post('/',status_code=status.HTTP_201_CREATED,response_model=UserResponse)
def create_user(user:UserCreate,db:Session =Depends(get_db)):
    # hashing the password
    hashed_password = utils.hash_password(user.password)
    user_dict = user.model_dump()
    user_dict["password"] = hashed_password

    new_user = models.User(**user_dict)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.get('/{id}',response_model=UserResponse)
def get_user(id:int,db:Session = Depends(get_db)):
    found_user = db.query(models.User).filter(models.User.id==id).first()
    if not found_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"data with id : {id} is not found")

    return found_user