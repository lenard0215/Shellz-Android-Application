from typing import List, Optional
from fastapi import HTTPException, status, Response, Depends, APIRouter
from sqlalchemy import func
from .. import models, schemas, oauth_user
from .. database import get_db
from sqlalchemy.orm import Session

router = APIRouter(prefix="/posts", tags=['Post'])

@router.get("/", response_model=List[schemas.PostResponse])
def get_posts(db:Session = Depends(get_db), current_user: int = 
                 Depends(oauth_user.get_current_user), limit: str = "100", search: Optional[str]=""):
    
    posts = db.query(models.Post.user_id, func.count(models.Post.user_id).label('total_posts') ,func.json_agg(func.json_build_object('post_user_id', 
                models.Post.user_id, 'user_name', models.Post.user_name,'profile_picture', models.Post.profile_picture,'post', 
                models.Post.post, 'user_files', models.Post.user_files, 'created_at', models.Post.created_at)).label('posts')).group_by(
                models.Post.user_id).order_by(models.Post.user_id).all()  
    print(posts)
    return posts

@router.post("/", status_code=status.HTTP_201_CREATED, response_model= schemas.CreatPostResponse)
def create_posts(post:schemas.PostCreate,db:Session = Depends(get_db), current_user: int = 
                 Depends(oauth_user.get_current_user)):
    user = db.query(models.User).filter(models.User.id == current_user.id).first()
    
    new_post = models.Post(user_id = current_user.id, user_name = user.user_name, profile_picture = user.profile_picture,**post.model_dump())
    
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.get("/{id}", response_model=schemas.CreatPostResponse)
def get_post(id: int, db:Session = Depends(get_db), current_user: int = 
                 Depends(oauth_user.get_current_user)):
    post = db.query(models.Post).filter(models.Post.post_id == id).first()
    
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f"post {id} was not found")
    return post

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int, db:Session = Depends(get_db), current_user: int = 
                 Depends(oauth_user.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.post_id == id)
    post = post_query.first()

    if post==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail= f"post {id} not found")

    if post.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            detail=f"Not Authorized")

    post_query.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}",response_model=schemas.CreatPostResponse)
def update_post(post: schemas.PostCreate, id:int,db:Session = Depends(get_db), current_user: int = 
                 Depends(oauth_user.get_current_user)):
    
    post_query = db.query(models.Post).filter(models.Post.post_id == id)
    
    updated_post = post_query.first()
    
    if updated_post==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail= f"post {id} not found")
    if updated_post.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            detail=f"Not authorized")

    post_query.update(post.model_dump(), synchronize_session=False)
    db.commit()
    return post_query.first()
