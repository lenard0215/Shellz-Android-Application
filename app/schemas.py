from typing import Optional
from pydantic import BaseModel, EmailStr, conint
from datetime import datetime
from pydantic import conint

class CreatPostResponse(BaseModel):
    post_id : int
    user_id : int
    user_name : str
    profile_picture: str
    post : str
    user_files: dict[str, list[str]]
    created_at : datetime
    class Config:
        orm_mode =True

class Posts(BaseModel):    
    post_user_id : int
    user_name : str
    profile_picture: str
    post : str
    user_files: dict[str, list[str]]
    created_at : datetime
    class Config:
        orm_mode =True

class PostResponse(BaseModel):
    user_id: int
    total_posts: int
    posts: list [Posts]

class PostCreate(BaseModel):
    post : str
    user_files: dict[str, list[str]]
    
class UserResponse(BaseModel):
    id: int
    first_name : str
    last_name : str
    user_name : str
    email : str
    bio : str
    profile_picture : str    
    created_at: datetime
    class Config:
        orm_mode =True

class UserRequest(BaseModel):    
    first_name : str
    last_name : str
    user_name : str
    email : EmailStr
    password : str
    bio : str
    profile_picture : str
    
class Userlogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class FirebaseToken(BaseModel):
    firebase_token: str
    
class UserToken(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

class TokenData(BaseModel):
    id: Optional[str] = None

class ContentResponse(BaseModel):
    appcontent_id : int
    content_type : str
    username: str
    profile_pic: str
    contentImageDescription : str
    contentVideoDescription : str
    contentVideo : str
    contentImage : str
    contentRowImages : list[object]
    contentGridImages : list[object]
    contentRowVideos : list[object]
    contentGridVideos :list[object]
    created_at : int
    class Config:
        orm_mode =True   

class SubscriptionsResponse(BaseModel):
    subscriptions_id : int
    media_type : str
    username: str
    profile_pic: str
    subscriptionsImageDescription : str
    subscriptionsVideoDescription : str
    subscriptionsVideo : str
    subscriptionsImage : str
    subscriptionsRowImages : list[object]
    subscriptionsGridImages : list[object]
    subscriptionsRowVideos : list[object]
    subscriptionsGridVideos :list[object]
    created_at : int
    class Config:
        orm_mode =True   

class ShortsResponse(BaseModel):
    shorts_id : int
    media_type : str
    username: str
    profile_pic: str
    shortsVideoDescription : str
    shortsVideo : str
    class Config:
        orm_mode =True   

class CreateCommentResponse(BaseModel):
    comment_id: int
    user_id: int
    selected_content_comment_id: int
    user_name: str
    profile_picture: str
    comment: str
    created_at: datetime

class GetCommentsResponse(BaseModel):
    selected_content_comment_id: int
    total_comments: int 
    comments: list[Comments]
    class Config:
        orm_mode =True

class GetShortsCommentsResponse(BaseModel):
    content_id: int
    grid_index: int
    video_index: int
    total_comments: int
    comments: list[Comments]
    class Config:
        orm_mode =True

class CreateCommentRequest(BaseModel):    
    selected_content_comment_id : int
    comment : str  

class CreateShortsCommentRequest(BaseModel):    
    content_id : int
    grid_index : int
    video_index : int
    comment : str  

class Comments(BaseModel): 
    comment_id : int
    user_id: int
    user_name: str
    profile_picture: str
    comment : str 
    created_at : datetime
    
class CreateLikesRequest(BaseModel):
    like_video_id : int
    like : bool  

class CreateLikesShortsRequest(BaseModel):
    content_id : int
    grid_index : int
    video_index : int
    like : bool  

class GetLikesResponse(BaseModel):
    like_video_id: int
    total_likes : int
    users_list: list[Selected_User]
    class Config:
        orm_mode =True

class GetContentShortsLikesResponse(BaseModel):
    content_id: int
    grid_index: int
    video_index: int
    total_likes : int
    users_list: list[Selected_User]
    class Config:
        orm_mode =True

class CreateDisLikesRequest(BaseModel):
    dislike_video_id : int
    dislike : bool

class GetDisLikesResponse(BaseModel):
    dislike_video_id: int
    total_dislikes : int
    users_list: list[Selected_User]
    class Config:
        orm_mode =True  

class Views_Request(BaseModel):
    view_video_id : int
    view: bool

class Views(BaseModel):
    user_id : int
    view_video_id : int
    created_at : datetime

class Create_Views_Response(BaseModel):
    views : Views
    msg: str 

class ViewsResponse(BaseModel):
    view_video_id: int
    total_views : int
    users_list: list[Selected_User]
    class Config:
        orm_mode =True

class Selected_User(BaseModel):
    user_id: int
    user_name: str
    created_at: datetime
   
class CreateApiMessage(BaseModel):
    msg: str





    