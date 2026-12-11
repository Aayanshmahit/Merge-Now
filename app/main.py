from fastapi import FastAPI , Depends
from sqlmodel import Session
from app.schemas import ExperienceCreateCheck , ExperiencePublic
from app.database import get_db_session , create_db_and_tables
from app.db_table import DB_Experience
from contextlib import asynccontextmanager
from sqlmodel import select
from fastapi import HTTPException

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    print("Server booting -> run startup setup here")
    yield
    print("Server shutting down")

app = FastAPI(lifespan=lifespan)

@app.post("/experience" , response_model = ExperiencePublic)
def post_experience(data : ExperienceCreateCheck , session : Session = Depends(get_db_session)):

    experience_obj = DB_Experience(
        title = data.title,
        body = data.body
    )

    session.add(experience_obj)
    session.commit()
    session.refresh(experience_obj)

    return experience_obj

@app.get("/experience" , response_model = list[ExperiencePublic])
def get_experience(session : Session = Depends(get_db_session)):

    statement = select(DB_Experience)
    result = session.exec(statement)
    return result.all()

@app.get("/experience/{id}" , response_model = ExperiencePublic)
def get_one_experience(id : int , session : Session = Depends(get_db_session)):

    if id is None:
        raise HTTPException(status_code = 404 , detail = "No Such Post found")
    one_post = session.get(DB_Experience ,id)
    return one_post

@app.delete("/experience/id")
def delete_experience(id : int , session : Session = Depends(get_db_session)):

    if id is None:
        raise HTTPException(status_code = 404 , detail = "No Such Post found that")
    deletion = session.get(DB_Experience , id)
    session.delete(deletion)
    session.commit
    return "Experience deleted successfully"
