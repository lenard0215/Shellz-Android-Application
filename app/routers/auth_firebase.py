
from fastapi import Depends, APIRouter, HTTPException, status
from sqlalchemy.orm import Session
from .. import oauth_user, schemas, database, models
from firebase_admin import auth

router = APIRouter(prefix="/auth-firebase", tags=['Authentication Firebase'])

@router.get("/",status_code=status.HTTP_201_CREATED, response_model= schemas.FirebaseToken)
def get_firebsase_token( db: Session = Depends(database.get_db),current_user: int = Depends(oauth_user.get_current_user)):

    user = db.query(models.User).filter(models.User.id==current_user.id).first()
    developer_claims = {
        "email": user.email
        }
    try:
        firebase_token = auth.create_custom_token(str(current_user.id), developer_claims)
        return { "firebase_token": firebase_token.decode("utf-8")}

    except Exception:
        raise HTTPException(status_code=status.HTTP_405_METHOD_NOT_ALLOWED, detail=f"Token not created")
    