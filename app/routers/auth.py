from fastapi import FastAPI,Depends,HTTPException,status,Response,APIRouter
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from ..database import get_db
from .. import schema,models,utils
from . import oauth
from .. import schema
router = APIRouter(
    tags = ["auth"]
    )

@router.post('/login',response_model=schema.Token)
def login(user: OAuth2PasswordRequestForm = Depends(), db:Session = Depends(get_db)):
    new_user =db.query(models.User).filter(models.User.email == user.username).first()
    if not new_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Invalid email or password")

    if not utils.verify_password(user.password,new_user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Invalid email or password")
    
    token = oauth.create_access_token(data={"user_id":new_user.id})
    return {"message":"Login successful","access_token":token,"token_type":"bearer"}