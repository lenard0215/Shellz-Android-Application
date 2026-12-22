from typing import List
from distro import like
from fastapi import HTTPException, status, Depends, APIRouter
from firebase_admin import db
from .. import models, schemas, oauth_user
from ..database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import func

router = APIRouter(prefix="/subscriptions/shorts-likes", tags=['Subscriptions Shorts Likes'], redirect_slashes=False)

@router.get("/", response_model= List[schemas.GetContentShortsLikesResponse])            
def get_likes( db:Session = Depends(get_db)):
    
    like = db.query(models.Subscriptions_Shorts_Likes.content_id, models.Subscriptions_Shorts_Likes.content_id,models.Subscriptions_Shorts_Likes.grid_index,models.Subscriptions_Shorts_Likes.video_index, func.count(models.Subscriptions_Shorts_Likes.video_index).label('total_likes'), 
                    func.json_agg(func.json_build_object('user_id', models.User.id, 'user_name', models.User.user_name,'created_at', 
                    models.Subscriptions_Shorts_Likes.created_at)).label('users_list')).join(models.User, 
                    models.User.id==models.Subscriptions_Shorts_Likes.user_id, isouter=False).group_by(models.Subscriptions_Shorts_Likes.video_index, models.Subscriptions_Shorts_Likes.content_id, models.Subscriptions_Shorts_Likes.grid_index,).all()
    return like

@router.post("/", status_code=status.HTTP_201_CREATED, response_model= schemas.CreateApiMessage)
def create_like(like:schemas.CreateLikesShortsRequest, db:Session = Depends(get_db), current_user: int = Depends(oauth_user.get_current_user)):    
    
    user = db.query(models.User).filter(models.User.id==current_user.id).first()
    
    like_query = db.query(models.Subscriptions_Shorts_Likes).filter(models.Subscriptions_Shorts_Likes.content_id==like.content_id, 
                models.Subscriptions_Shorts_Likes.grid_index==like.grid_index, models.Subscriptions_Shorts_Likes.video_index==like.video_index, 
                models.Subscriptions_Shorts_Likes.user_id==current_user.id)
    found_like = like_query.first()
    
    if(like.like == True):
        if(found_like):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"{user.user_name} has already liked content {like.video_index}.")
        new_like = models.Subscriptions_Shorts_Likes(content_id=like.content_id, grid_index=like.grid_index, video_index=like.video_index, user_id = current_user.id)
        db.add(new_like)
        db.commit()
        return {"msg": f"{user.user_name} successfully like content {like.video_index}."}
    elif(like.like==False):
        if not found_like:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No likes found for user {current_user.id}")

        like_query.delete(synchronize_session=False)
        db.commit()
        return {"msg": f"{user.user_name} successfully unlike content {like.video_index}."}
    