from fastapi import fastapi
from app.routers import chat, summarize


app = FastAPI()

app.include_router(chat.router)