

from .database import Base
from sqlalchemy.sql.expression import text
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy import  ARRAY, JSON, Boolean, Column, ForeignKey, Identity, Integer, String, LargeBinary, Enum as PgEnum
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    user_name= Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    password = Column(LargeBinary, nullable=False)
    bio= Column(String, nullable=True)
    profile_picture=Column(String, nullable=True)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

class Post(Base):
    __tablename__ ="posts"
    post_id = Column(Integer, primary_key=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    user_name = Column(String, nullable=False, default="user123")
    profile_picture = Column(String, nullable= False)
    post = Column(String, nullable=False, server_default="Create a Post...")
    user_files= Column(JSON, nullable=True)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))
 
class Content_Comments(Base):
    __tablename__ ="content_comments"
    comment_id = Column(Integer, primary_key=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    selected_content_comment_id = Column(Integer, ForeignKey("app_contents.appcontent_id", ondelete="CASCADE"), nullable=False)
    user_name = Column(String, nullable=True)
    profile_picture = Column(String, nullable= True)
    comment = Column(String, nullable=False)      
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

class Content_Shorts_Comments(Base):
    __tablename__ ="content_shorts_comments"
    comment_id = Column(Integer, primary_key=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    content_id = Column(Integer, ForeignKey("app_contents.appcontent_id", ondelete="CASCADE"), nullable=False)
    grid_index = Column(Integer, nullable=False)
    video_index = Column(Integer, nullable=False)
    user_name = Column(String, nullable=True)
    profile_picture = Column(String, nullable= True)
    comment = Column(String, nullable=False)      
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

class Subscriptions_Shorts_Comments(Base):
    __tablename__ ="subscriptions_shorts_comments"
    comment_id = Column(Integer, primary_key=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    content_id = Column(Integer, ForeignKey("app_contents.appcontent_id", ondelete="CASCADE"), nullable=False)
    grid_index = Column(Integer, nullable=False)
    video_index = Column(Integer, nullable=False)
    user_name = Column(String, nullable=True)
    profile_picture = Column(String, nullable= True)
    comment = Column(String, nullable=False)      
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

class Shorts_Comments(Base):
    __tablename__ ="shorts_comments"
    comment_id = Column(Integer, primary_key=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    selected_content_comment_id = Column(Integer, ForeignKey("shorts.shorts_id", ondelete="CASCADE"), nullable=False)
    user_name = Column(String, nullable=True)
    profile_picture = Column(String, nullable= True)
    comment = Column(String, nullable=False)      
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))
    
class Subscriptions_Comments(Base):
    __tablename__ ="subscriptions_comments"
    comment_id = Column(Integer, primary_key=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    selected_content_comment_id = Column(Integer, nullable=False)
    user_name = Column(String, nullable=True)
    profile_picture = Column(String, nullable= True)
    comment = Column(String, nullable=False)      
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))
    
class Content_Likes(Base):
    __tablename__ ="content_likes"   
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key = True)
    like_video_id = Column(Integer, ForeignKey("app_contents.appcontent_id", ondelete="CASCADE"), primary_key = True)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

class Subscriptions_Likes(Base):
    __tablename__ ="subscriptions_likes"   
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key = True)
    like_video_id = Column(Integer, primary_key = True, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

class Shorts_Likes(Base):
    __tablename__ ="shorts_likes"   
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key = True)
    like_video_id = Column(Integer, ForeignKey("shorts.shorts_id", ondelete="CASCADE"), primary_key = True)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

class Content_Shorts_Likes(Base):
    __tablename__ ="content_shorts_likes"   
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key = True)
    content_id = Column(Integer, ForeignKey("app_contents.appcontent_id", ondelete="CASCADE"), primary_key=True)
    grid_index = Column(Integer, primary_key = True, nullable=False)
    video_index = Column(Integer, primary_key = True, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

class Subscriptions_Shorts_Likes(Base):
    __tablename__ ="subscriptions_shorts_likes"   
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key = True)
    content_id = Column(Integer,  primary_key=True, nullable=False)
    grid_index = Column(Integer, primary_key = True, nullable=False)
    video_index = Column(Integer, primary_key = True, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

class Content_DisLikes(Base):
    __tablename__ ="content_dislikes"
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key= True)
    dislike_video_id = Column(Integer, ForeignKey("app_contents.appcontent_id", ondelete="CASCADE"), primary_key= True)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

class Shorts_DisLikes(Base):
    __tablename__ ="shorts_dislikes"
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key= True)
    dislike_video_id = Column(Integer, ForeignKey("shorts.shorts_id", ondelete="CASCADE"), primary_key= True)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

class Subscriptions_DisLikes(Base):
    __tablename__ ="subscriptions_dislikes"
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key= True)
    dislike_video_id = Column(Integer, primary_key = True, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

class Content_Views(Base):
    __tablename__ = "content_views"
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    view_video_id = Column(Integer, ForeignKey("app_contents.appcontent_id", ondelete="CASCADE"), primary_key=True)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

class Subscriptions_Views(Base):
    __tablename__ = "subscriptions_views"
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    view_video_id = Column(Integer, primary_key = True, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))


class AppContents(Base):
    __tablename__ ="app_contents"
    appcontent_id = Column(Integer, primary_key=True, nullable=False)
    content_type = Column(String, nullable=False)
    username = Column(String, nullable=False)
    profile_pic = Column(String, nullable= False)
    contentImageDescription = Column(String, nullable=False)
    contentVideoDescription = Column(String, nullable=False)
    contentVideo =Column(String, nullable=False)
    contentImage = Column(String, nullable=False)    
    contentRowImages = Column(ARRAY(JSON), nullable=False)
    contentGridImages = Column(ARRAY(JSON), nullable=False)
    contentRowVideos = Column(ARRAY(JSON), nullable=False)
    contentGridVideos = Column(ARRAY(JSON), nullable=False)
    created_at = Column(Integer, nullable=False) 

class Subscriptions(Base):
    __tablename__ ="subscriptions"
    subscriptions_id = Column(Integer, primary_key=True, nullable=False)
    media_type = Column(String, nullable=False)
    username = Column(String, nullable=True)
    profile_pic = Column(String, nullable= True)
    subscriptionsImageDescription = Column(String, nullable=False)
    subscriptionsVideoDescription = Column(String, nullable=False)
    subscriptionsVideo =Column(String, nullable=True)
    subscriptionsImage = Column(String, nullable=True)    
    subscriptionsRowImages = Column(ARRAY(JSON), nullable=True)
    subscriptionsGridImages = Column(ARRAY(JSON), nullable=True)
    subscriptionsRowVideos = Column(ARRAY(JSON), nullable=True)
    subscriptionsGridVideos = Column(ARRAY(JSON), nullable=True)
    created_at = Column(Integer, nullable=False)  

class Shorts(Base):
    __tablename__ ="shorts"
    shorts_id = Column(Integer, primary_key=True, nullable=False)
    media_type = Column(String, nullable=False)
    username = Column(String, nullable=True)
    profile_pic = Column(String, nullable= True)
    shortsVideoDescription = Column(String, nullable=False)
    shortsVideo =Column(String, nullable=True)  
    


