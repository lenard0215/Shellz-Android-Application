from typing import List
from fastapi import HTTPException, status, Depends, APIRouter
from .. import models, schemas, oauth_user
from ..database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import func


router = APIRouter(prefix="/content/dislikes", tags=['Content DisLikes'], redirect_slashes=False)

@router.get("/", response_model= List[schemas.GetDisLikesResponse])
            
def get_dislikes( db:Session = Depends(get_db), current_user: int = Depends(oauth_user.get_current_user)):
    dislike = db.query(models.Content_DisLikes.dislike_video_id, func.count(models.Content_DisLikes.dislike_video_id).label('total_dislikes'), 
                       func.json_agg(func.json_build_object('user_id', models.User.id, 'user_name', models.User.user_name,'created_at', models.Content_DisLikes.created_at)).label('users_list')).join(models.User, 
               models.User.id==models.Content_DisLikes.user_id, isouter=False).group_by(models.Content_DisLikes.dislike_video_id).order_by(
               models.Content_DisLikes.dislike_video_id).all()
    return dislike

@router.post("/", status_code=status.HTTP_201_CREATED, response_model= schemas.CreateApiMessage)
def create_dislike(dislike:schemas.CreateDisLikesRequest, db:Session = Depends(get_db), current_user: int = Depends(oauth_user.get_current_user)):    
    
    user = db.query(models.User).filter(models.User.id==current_user.id).first()
    content_query = db.query(models.AppContents).filter(models.AppContents.appcontent_id==dislike.dislike_video_id).first()
    
    if content_query == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'No content available for content {dislike.dislike_video_id} ')


    dislike_query = db.query(models.Content_DisLikes).filter(models.Content_DisLikes.dislike_video_id==dislike.dislike_video_id, 
                models.Content_DisLikes.user_id==current_user.id)
    found_dislike = dislike_query.first()
    
    if(dislike.dislike == True):
        if(found_dislike):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"{user.user_name} has already disliked content {dislike.dislike_video_id}.")
        new_dislike = models.Content_DisLikes(dislike_video_id = dislike.dislike_video_id, user_id = current_user.id)
        db.add(new_dislike)
        db.commit()
        return {"msg": f"{user.user_name} successfully dislike content {dislike.dislike_video_id}."}
    elif(dislike.dislike == False):
        if not found_dislike:
           raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Content {dislike.dislike_video_id} has no dislikes")

        dislike_query.delete(synchronize_session=False)
        db.commit()
        return {"msg": f"{user.user_name} dislike for content {dislike.dislike_video_id} was successfully deleted."}
    