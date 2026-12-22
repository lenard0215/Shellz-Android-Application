from typing import List
from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from random import randrange
from psycopg2.extras import RealDictCursor
from .. import models, schemas, utils, oauth_user
from ..database import SessionLocal, engine, get_db
from sqlalchemy.orm import Session
from sqlalchemy import func


router = APIRouter(prefix="/shorts/comments", tags=['Shorts Comments'], redirect_slashes=False)

@router.get("/", response_model=List[schemas.GetCommentsResponse])
def get_comments( db:Session = Depends(get_db)):
    
    comments = db.query(models.Shorts_Comments.selected_content_comment_id, func.count(models.Shorts_Comments.selected_content_comment_id).label('total_comments'), 
                func.json_agg(func.json_build_object('comment_id', models.Shorts_Comments.comment_id,'user_id', models.Shorts_Comments.user_id, 
                'user_name', models.Shorts_Comments.user_name,'profile_picture', models.Shorts_Comments.profile_picture,'created_at', 
                models.Shorts_Comments.created_at,'comment', models.Shorts_Comments.comment)).label('comments')).group_by(
                models.Shorts_Comments.selected_content_comment_id).order_by(models.Shorts_Comments.selected_content_comment_id).all()
   
    #print(comments)
    return comments


@router.post("/", status_code=status.HTTP_201_CREATED, response_model= schemas.Comments)
def create_comment(comment:schemas.CreateCommentRequest, db:Session = Depends(get_db), current_user: int = 
                 Depends(oauth_user.get_current_user)):
    
    user = db.query(models.User).filter(models.User.id==current_user.id).first()

    content_query = db.query(models.Shorts).filter(models.Shorts.shorts_id==comment.selected_content_comment_id).first()
    
    if content_query == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'No content available for content {comment.selected_content_comment_id}')
                            
    new_comment = models.Shorts_Comments(user_id = current_user.id, user_name = user.user_name, profile_picture=user.profile_picture, **comment.model_dump())
   # print(new_comment)
    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)
    return new_comment

@router.get("/{id}", response_model=schemas.Comments)
def get_comment(id: int, db:Session = Depends(get_db), current_user: int = Depends(oauth_user.get_current_user)):
    comment = db.query(models.Shorts_Comments).filter(models.Shorts_Comments.comment_id == id).first()
    
    if not comment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f"user {id} was not found")
    return comment

@router.put("/{id}", response_model=schemas.Comments)
def update_comment(comment: schemas.CreateCommentRequest, id: int, db:Session = Depends(get_db), 
                current_user: int = Depends(oauth_user.get_current_user)):
    
    comment_query = db.query(models.Shorts_Comments).filter(models.Shorts_Comments.comment_id==id)
    updated_comment = comment_query.first()
   
    if updated_comment == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail= f"comment {id} not found")
    if updated_comment.user_id != current_user.id:
       raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not Authorized")
    
    comment_query.update(comment.model_dump(), synchronize_session=False)
    db.commit() 
    db.refresh(comment_query.first())     
    return comment_query.first()

@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_comment(id: int, db:Session = Depends(get_db), 
                current_user: int = Depends(oauth_user.get_current_user)):

    comment_query = db.query(models.Shorts_Comments).filter(models.Shorts_Comments.comment_id==id)
    deleted_comment = comment_query.first()
    
    if deleted_comment == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail= f"post {id} not found")
    if deleted_comment.user_id != current_user.id:
       raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not Authorized")

    comment_query.delete(synchronize_session=False)
    print(current_user.id)
    db.commit()
    #db.refresh()
    return Response(status_code=status.HTTP_204_NO_CONTENT)