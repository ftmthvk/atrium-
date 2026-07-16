from sqlalchemy import Column, Integer, String
from database import Base


# ---------------- USERS ----------------

class UserDB(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)



# ---------------- TASKS ----------------

class TaskDB(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)



# ---------------- ATRIUM LOGS ----------------

class AtriumLogDB(Base):
    __tablename__ = "atrium_logs"

    id = Column(Integer, primary_key=True, index=True)

    inside_temp = Column(Integer)
    outside_temp = Column(Integer)

    noise = Column(String)

    event = Column(String)

    time_of_day = Column(String)

    recommendation = Column(String)