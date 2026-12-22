from typing import List, Optional
from fastapi import Depends, APIRouter
from .. import models, schemas
from ..database import get_db
from sqlalchemy.orm import Session

router = APIRouter(prefix="/shorts", tags=['Shorts'])

@router.get("/",response_model= List[schemas.ShortsResponse])
def get_content(db:Session = Depends(get_db), limit:str = "100", search:Optional[str] = "" ):
    shorts = db.query(models.Shorts).filter((models.Shorts.shortsVideoDescription).contains(search)).limit(limit).all()
    
    return shorts