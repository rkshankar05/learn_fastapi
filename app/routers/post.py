from fastapi import FastAPI,Depends,HTTPException,status,Response,APIRouter
from .. import models
from ..schema import PostBase,PostCreate,PostResponse,PostOut
from ..database import get_db
from sqlalchemy.orm import Session
from typing import List,Optional
from . import oauth
from sqlalchemy import func

router = APIRouter(
    prefix="/db_post",
    tags=["db_post"]
)


#@router.get('/',response_model=List[PostResponse])
@router.get("/", response_model=List[PostOut])
def get_post(db:Session = Depends(get_db),current_user:int=Depends(oauth.get_current_user),limit:int= 10,skip:int=0,search:Optional[str] = ""):
    data = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()

    post_data = db.query(models.Post,func.count(models.Vote.post_id).label("vote")).join(models.Vote,models.Vote.post_id==models.Post.id,isouter=True).group_by(models.Post.id).all()
    
    return post_data



@router.post('/',status_code=status.HTTP_201_CREATED,response_model=PostResponse)
def create_post(post:PostCreate,db:Session = Depends(get_db),current_user: int = Depends(oauth.get_current_user)):
    #post = db.query(models.Post).all()
    #print(**post.dict())
    #new_post = models.Post(title=post.title,content=post.content,published=post.publised)
    new_post = models.Post(**post.dict(), user_id=current_user.id)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.get('/{id}',response_model=PostOut)
def retrive(id:int,db:Session = Depends(get_db),current_user: int = Depends(oauth.get_current_user)):
    post =  db.query(models.Post).filter(models.Post.id==id).first()
    post_data = db.query(models.Post,func.count(models.Vote.post_id).label("vote")).join(models.Vote,models.Vote.post_id==models.Post.id,isouter=True).group_by(models.Post.id).first()
    
    #print(current_user.password)
    if post_data:
        return post_data
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"data with id : {id} is not found")


@router.put('/{id}', response_model=PostResponse)
def update_db(id: int, post: PostCreate, db: Session = Depends(get_db),current_user: int = Depends(oauth.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    update_post = post_query.first()
    if update_post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"data with id : {id} is not found"
        )
    if update_post.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Not authorized to perform requested action")
    post_query.update(
        post.model_dump(),
        synchronize_session=False
    )

    db.commit()

    return post_query.first()
    

@router.delete('/{id}')
def delete_db(id:int,db:Session = Depends(get_db),current_user: int = Depends(oauth.get_current_user)):
    post = db.query(models.Post).filter(models.Post.id==id)
    if post.first() == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"data with id : {id} is not found")

    if post.first().user_id!= current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Not authorized to perform requested action")
    post.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

