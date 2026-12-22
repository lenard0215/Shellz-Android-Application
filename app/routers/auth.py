from fastapi import HTTPException, status, Depends, APIRouter
from sqlalchemy.orm import Session
from .. import database, schemas, models,utils, oauth_user
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
import firebase_admin
from firebase_admin import auth, credentials

router = APIRouter(tags=['Authentication'])

@router.post('/login', response_model=schemas.Token)
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):

    user = db.query(models.User).filter(models.User.email == user_credentials.username).first()

    print(type(user_credentials.password))
    print(user.password)
    
    pwd_check = utils.verify_password(user_credentials.password, user.password)
    print(pwd_check)

    if not user: 
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, 
                            detail=f"Invalid Credentials")
    if not utils.verify_password(user_credentials.password, user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Invalid Credentials")
    
    access_token = oauth_user.create_access_token(data={"user_id": user.id})

    return {"access_token":access_token, "token_type": "bearer"}

