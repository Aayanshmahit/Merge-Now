from sqlmodel import Field , SQLModel
from datetime import UTC , datetime

def get_now():
    return datetime.now(UTC)

class DB_Experience(SQLModel , table = True):
    id : int | None = Field(primary_key = True , default = None)
    title : str
    body : str
    created_at : datetime = Field(default_factory = get_now)