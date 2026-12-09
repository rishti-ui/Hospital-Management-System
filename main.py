from fastapi import FastAPI
from database import get_db,engine,Base
import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/healthy")
def chechk_health():
    return {"status":"healthy"}