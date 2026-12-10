from pydantic import BaseModel , Field

class ExperienceCreateCheck(BaseModel):
    title : str = Field(min_length = 1)
    body : str

class ExperiencePublic(BaseModel):
    title : str
    body : str