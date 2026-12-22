from typing import List
from fastapi import HTTPException, status, Depends, APIRouter
from .. import models, schemas, oauth_user
from ..database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import func


router = APIRouter(prefix="/subscriptions/likes", tags=['Subscriptions Likes'], redirect_slashes=False)

@router.get("/", response_model= List[schemas.GetLikesResponse])            
def get_likes( db:Session = Depends(get_db)):
    
    like = db.query(models.Subscriptions_Likes.like_video_id, func.count(models.Subscriptions_Likes.like_video_id).label('total_likes'), 
                        func.json_agg(func.json_build_object('user_id', models.User.id, 'user_name', models.User.user_name,'created_at', models.Subscriptions_Likes.created_at)).label('users_list')).join(models.User, 
                models.User.id==models.Subscriptions_Likes.user_id, isouter=False).group_by(models.Subscriptions_Likes.like_video_id).order_by(
                models.Subscriptions_Likes.like_video_id).all()
    return like

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.CreateApiMessage)
def create_like(like:schemas.CreateLikesRequest, db:Session = Depends(get_db), current_user: int = Depends(oauth_user.get_current_user)):    
    
    user = db.query(models.User).filter(models.User.id==current_user.id).first()
    
   # content_query = db.query(models.Subscriptions).filter(models.Subscriptions.subscriptions_id==like.like_video_id).first()
    
   # if content_query == None:
    #    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No content {like.like_video_id} available. ")

    like_query = db.query(models.Subscriptions_Likes).filter(models.Subscriptions_Likes.like_video_id==like.like_video_id, 
                                                       models.Subscriptions_Likes.user_id==current_user.id)
    found_like = like_query.first()
    
    if(like.like == True):
        if(found_like):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"{user.user_name} has already liked content {like.like_video_id}.")
        new_like = models.Subscriptions_Likes(like_video_id = like.like_video_id, user_id = current_user.id)
        db.add(new_like)
        db.commit()
        return {"msg": f"{user.user_name} successfully like content {like.like_video_id}"}
    elif(like.like==False):
        if not found_like:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No likes found for user {current_user.id}")

        like_query.delete(synchronize_session=False)
        db.commit()
        return {"msg": f"{user.user_name} successfully unlike content {like.like_video_id}."}
    