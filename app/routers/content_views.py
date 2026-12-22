from typing import List
from fastapi import HTTPException, status, Depends, APIRouter
from .. import models, schemas, oauth_user
from ..database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import func


router = APIRouter(prefix="/content/views", tags=['Content Views'], redirect_slashes=False)

@router.get("/", response_model= List[schemas.ViewsResponse])            
def get_views( db:Session = Depends(get_db)):
    
    views = db.query(models.Content_Views.view_video_id, func.count(models.Content_Views.view_video_id).label('total_views'), 
                    func.json_agg(func.json_build_object('user_id', models.User.id, 'user_name', models.User.user_name,'created_at', models.Content_Views.created_at)).label('users_list')).join(models.User, 
            models.User.id==models.Content_Views.user_id, isouter=False).group_by(models.Content_Views.view_video_id).order_by(
            models.Content_Views.view_video_id).all()
    
    return views

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.Create_Views_Response)
def create_views(views:schemas.Views_Request, db:Session = Depends(get_db), current_user: int = Depends(oauth_user.get_current_user)):    
    
    content_query = db.query(models.AppContents).join(models.Content_Views, models.AppContents.appcontent_id==views.view_video_id, 
            isouter=False).join(models.User, models.User.id==current_user.id, isouter=False).filter(models.AppContents.appcontent_id==views.view_video_id, 
                        models.User.id==current_user.id).first()
        
    if not content_query:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'No content views or user details is available for content {views.view_video_id}')

    views_query = db.query(models.Content_Views).filter(models.Content_Views.view_video_id==views.view_video_id, 
                                                        models.Content_Views.user_id==current_user.id).first()
    #found_views = views_query.first()
    
    if(views.view == True):
        
        if(views_query):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f'Content {views.view_video_id} has alredy been viewed by user {current_user.id}')
        
        new_views = models.Content_Views(view_video_id = views.view_video_id, user_id = current_user.id)
        db.add(new_views)
        db.commit()
        return {"views": new_views, "msg": f'Content {views.view_video_id} was successfully viewed'}
    
    elif(views.view == False):
        if not views_query:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f'No views found for Content {views.view_video_id}')
        old_views = models.Content_Views(view_video_id = views.view_video_id, user_id = current_user.id, created_at = views_query.created_at)
    
        return {"views": old_views, "msg": f'Content {views.view_video_id} was viewed already'}
    