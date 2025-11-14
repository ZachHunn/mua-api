from fastapi import FastAPI
from app.dependencies import SessionDep
from app.db.database import create_db_and_tables

app = FastAPI()


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


@app.get("/")
async def index():
    return {"message": "Hello World"}
