from fastapi import FastAPI , Depends
from sqlmodel import Session
from pydantic import experience
from database import get_db_session

app = FastAPI()

@app.post("/Post")
def create_experience(session : Session = Depends(get_db_session) , exp : experiencee):
    #connection open --> how exactly session works in fastapi means calling after defining a session 
    #if data given is not as same format as pydantic then reject it --> how pydatic works actually in fastapi --> kyuki humko pata hi nahi hai ki yaha check karna v hota hai ya pydantic apne aap reject kar deta hai
    #data aaya --> save karo postgre me --> table pehle create hua hai ??? aur table hai to uske andar hai kya kya 
    # is me ye karna hai hoga ki agr user logged in hai tabhi wo post kar skta hai
    #return post