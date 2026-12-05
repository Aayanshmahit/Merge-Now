from fastapi import FastAPI , Depends
from sqlmodel import Session
from schemas import ExperienceCreate
from database import get_db_session

app = FastAPI()

@app.post("/Post")
def create_experience(exp : ExperienceCreate , session : Session = Depends(get_db_session)):