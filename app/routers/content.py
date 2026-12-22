from typing import List, Optional
from fastapi import Depends, APIRouter
from .. import models, schemas
from .. database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import asc

router = APIRouter(prefix="/contents", tags=['Content'])

@router.get("/",response_model= List[schemas.ContentResponse])
def get_content(db:Session = Depends(get_db), limit:str = "500", search:Optional[str] = "" ):
    contents = db.query(models.AppContents).order_by(
            asc(models.AppContents.appcontent_id)).filter((models.AppContents.contentVideoDescription or models.AppContents.contentImageDescription).contains(search)).limit(limit).all()
    
    return contents