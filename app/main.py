from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="AutoSage - AI Vehicle Expert")

app.include_router(router)
