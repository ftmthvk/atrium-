from pydantic import BaseModel


# -------- USERS --------

class UserCreate(BaseModel):
    name: str


class User(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True



# -------- TASKS --------

class TaskCreate(BaseModel):
    title: str


class Task(BaseModel):
    id: int
    title: str

    class Config:
        from_attributes = True



# -------- ATRIUM --------

class AtriumLog(BaseModel):
    id: int
    inside_temp: int
    outside_temp: int
    noise: str
    event: str
    time_of_day: str
    recommendation: str

    class Config:
        from_attributes = True