from typing import List, Optional
from fastapi import Depends, APIRouter
from .. import models, schemas
from ..database import get_db
from sqlalchemy.orm import Session

router = APIRouter(prefix="/subscriptions", tags=['Subscriptions'])

@router.get("/",response_model= List[schemas.SubscriptionsResponse])
def get_content(db:Session = Depends(get_db), limit:str = "100", search:Optional[str] = "" ):
    subscriptions = db.query(models.Subscriptions).filter((models.Subscriptions.subscriptionsVideoDescription or 
                models.Subscriptions.subscriptionsImageDescription).contains(search)).limit(limit).all()
    
    return subscriptions