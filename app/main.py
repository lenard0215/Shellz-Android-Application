
import base64
import uvicorn, asyncio, asyncpg, json
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from . import models
from passlib.context import CryptContext
from .database import ASYNC_DATABASE_URL
from .config import settings
from .routers import (content_comments, content_dislikes, content_likes, content, content_views, post, auth, shorts, subscriptions,  
                      login, users,shorts_dislike, shorts_comments, shorts_likes, subscriptions_dislikes, subscriptions_comments, 
                      subscriptions_likes, subscriptions_views, auth_firebase, content_shorts_likes,subscriptions_shorts_likes, 
                      content_shorts_comments, subscriptions_shorts_comment)

import firebase_admin
from firebase_admin import credentials
import logging
from .connection_manager import ConnectionManager
from contextlib import asynccontextmanager
from .notify import PostgresNotification
from fastapi.middleware.cors import CORSMiddleware
import os
from google import genai

decode_bytes = base64.b64decode(settings.firebase_credentials)
credentials_dict = json.loads(decode_bytes.decode('utf-8'))
cred = credentials.Certificate(credentials_dict)
firebase_admin.initialize_app(cred)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

manager = ConnectionManager()
notifier = None

async def handle_postgres_notification(data: str):
    """Handle PostgreSQL notifications and broadcast to WebSocket clients"""
    await manager.broadcast(data)

async def start_postgres_listener():
    """Start the PostgreSQL listener"""
    try:
        await notifier.listen_to_channel('notification_events')
        await notifier.start_listening()
    except Exception as e:
        logger.error(f"Error in PostgreSQL listener: {e}")

@asynccontextmanager
async def lifespan(app: FastAPI):
    global notifier

    pwd_context = CryptContext(schemes=["bcrypt"], deprecated = "auto")
  #  models.Base.metadata.create_all(bind=engine)
   # logger.info("Database tables created")

    url = ASYNC_DATABASE_URL
    if url.startswith("postgresql+asyncpg://"):
        url = url.replace("postgresql+asyncpg://", "postgresql://")


    notifier = PostgresNotification(database_url=url)
    notifier.add_listener(handle_postgres_notification)

    # Start listening in background
    task = asyncio.create_task(start_postgres_listener())

    yield

# Shutdown
    task.cancel()
    if notifier:
        await notifier.disconnect()

app= FastAPI(lifespan=lifespan)

if __name__ == '__main__':
    uvicorn.run('app.main:app', 
                host= "0.0.0.0",
                port = 8080,
                log_level = "debug" )

origins = ["*"]

app.add_middleware(
    CORSMiddleware,     
    allow_origins = origins,
    allow_credentials = True,
    allow_methods=["*"],
    allow_headers=["*"])


"""async def progres_listener():
    conn = await asyncpg.connect(SQLALCHEMY_DATABASE_URL)

    def listener (conn, pid,payload):
        data = json.load(payload)
        print(f"Table: {data['table']}, Action: {data['action']}, Data: {data['data']}")

    await conn.add_listener('notify_event', listener)

    while True: 
        await asyncio.sleep(3600)

app.on_event """


@app.get("/")
def root():
    return {"message": "Welcome to Shellz Android Application"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time updates"""
    await manager.connect(websocket)
    try:
        while True:
            # Keep connection alive
            data = await websocket.receive_text()
            await websocket.send_text(f"Message text was: {data}")
    except WebSocketDisconnect:
        manager.disconnect(websocket)

app.include_router(users.router)
app.include_router(login.router)
app.include_router(post.router)
app.include_router(auth.router)
app.include_router(content.router)
app.include_router(content_likes.router)
app.include_router(content_dislikes.router)
app.include_router(content_comments.router)
app.include_router(content_views.router)
app.include_router(subscriptions.router)
app.include_router(subscriptions_likes.router)
app.include_router(subscriptions_dislikes.router)
app.include_router(subscriptions_comments.router)
app.include_router(subscriptions_views.router)
app.include_router(shorts.router)
app.include_router(shorts_comments.router)
app.include_router(shorts_likes.router)
app.include_router(shorts_dislike.router)
app.include_router(auth_firebase.router)
app.include_router(content_shorts_likes.router)
app.include_router(content_shorts_comments.router)
app.include_router(subscriptions_shorts_likes.router)
app.include_router(subscriptions_shorts_comment.router)
logger.info(f" Application Started")



