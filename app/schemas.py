from pydantic import BaseModel , Field

class ExperienceCreate(BaseModel):
    title : str = Field(min_length = 1)
    body : str