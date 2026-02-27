'''
import logging
from fastapi import FastAPI, HTTPException, status
#from .models.base import Base
from .models.user import User

from .routes.database import engine
from . import auth
from fastapi.staticfiles import StaticFiles



logger = logging.getLogger(__name__)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title = "my app",
    version = "0.0.1",
    description = "welcome to my small app"
    )
app.include_router(users.router)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
def index():
    return {
        "message":"hello world"
    }
'''
from fastapi import FastAPI
from app.routes import user

import os
from app.models.base import Base
from app.routes.database import engine



app = FastAPI()
Base.metadata.create_all(bind=engine)

app.include_router(user.router)
@app.get("/")
def index():
    return {
        "message": "welcome to my profile setup"
    }
