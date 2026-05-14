from fastapi import FastAPI
from app.routes import router
from app import database

app = FastAPI()
database.init_db()
app.include_router(router)