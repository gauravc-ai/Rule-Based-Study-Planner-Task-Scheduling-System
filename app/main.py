from fastapi import FastAPI
from app.chat.chat import chat_router
from app.db.init_db import init_db

app = FastAPI()

@app.on_event("startup")
def startup():
    init_db()

app.include_router(chat_router)
