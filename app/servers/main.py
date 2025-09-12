
from fastapi import FastAPI
from app.routes.routes import router
from app.servers.database import init_db

app = FastAPI()

@app.on_event("startup")
async def start_db():
    await init_db()

app.include_router(router, tags=["Product Reviews"], prefix="/reviews")
