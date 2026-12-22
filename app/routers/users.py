from typing import List
from fastapi import HTTPException, status, Response, Depends, APIRouter
from .. import models, schemas, utils, oauth_user
from .. database import get_db
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError


router = APIRouter(prefix="/users", tags=['Users'], redirect_slashes=False)

@router.get("/", response_model=List[schemas.UserResponse])
def get_users( db:Session = Depends(get_db),current_user: int = 
                 Depends(oauth_user.get_current_user)):
    users = db.query(models.User).order_by(models.User.id.asc()).all()
    return users

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.UserResponse)
def create_user(user: schemas.UserRequest, db:Session = Depends(get_db)):
    
    hashed_password = utils.hash_password(user.password)
    print(user.password)
    print(hashed_password)
    print(type(hashed_password))

    user.password = hashed_password    
    new_user = models.User(**user.model_dump())
    db.add(new_user)
    try:
        db.commit()
        db.refresh(new_user)
        return new_user
    except IntegrityError as e:
        db.rollback() # Always rollback a session after a failure

        if "users_email_key" in str(e.orig):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f'The current user email already exist')
        
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'database integrity error has occurred')
    
@router.get("/{id}", response_model=schemas.UserResponse)
def get_user(id: int, db:Session = Depends(get_db), current_user: int = Depends(oauth_user.get_current_user)):
    user = db.query(models.User).filter(models.User.id == id).first()
    
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f"user {id} was not found")
    return user

@router.put("/{id}", response_model=schemas.UserResponse)
def update_user(user: schemas.UserRequest, id: int, db:Session = Depends(get_db), 
                current_user: int = Depends(oauth_user.get_current_user)):

    hash_password = utils.hash_password(user.password)
    
    user_query = db.query(models.User).filter(models.User.id==id)
    updated_user = user_query.first()

    if updated_user == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail= f"post {id} not found")
    if id != current_user.id:
       raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not Authorized")

    if utils.verify_password(user.password, updated_user.password): 
            user.password = updated_user.password
    else: 
            user.password = hash_password
    
    user_query.update(user.model_dump(), synchronize_session=False)
    db.commit() 
    db.refresh(user_query.first())     
    return user_query.first()

@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_user(id: int, db:Session = Depends(get_db), 
                current_user: int = Depends(oauth_user.get_current_user)):

    user_query = db.query(models.User).filter(models.User.id==id)
    deleted_user = user_query.first()
    
    if deleted_user == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail= f"post {id} not found")
    if id != current_user.id:
       raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not Authorized")

    user_query.delete(synchronize_session=False)
    print(current_user.id)
    db.commit()
    #db.refresh()
    return Response(status_code=status.HTTP_204_NO_CONTENT)