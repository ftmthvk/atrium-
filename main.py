from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from typing import Optional

from telegram_reader import get_latest_message
from telegram_parser import parse_message   # make sure this file exists!

import models
import schemas
from database import engine, SessionLocal

# create tables
models.Base.metadata.create_all(bind=engine)

# ONE app only
app = FastAPI()
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- DATABASE ----------------

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------- TELEGRAM TEST ----------------

@app.get("/telegram")
def telegram_test():
    msg = get_latest_message()

    return {
        "last_message": msg
    }


# ---------------- ATRIUM LIVE ----------------

@app.get("/atrium-status")
def atrium_status():
    message = get_latest_message()

    # DEBUG
    print("RAW MESSAGE:", message)
    print("TYPE:", type(message))

    # 🛑 fix non-string
    if isinstance(message, dict):
        message = message.get("text")

    if hasattr(message, "text"):
        message = message.text

    if not isinstance(message, str):
        return {
            "temperature": None,
            "light": "unknown",
            "noise": "unknown",
            "recommendation": "Invalid message format",
            "category": "unknown"
        }

    parsed = parse_message(message)

    return {
        "temperature": parsed["temperature"],
        "light": parsed["light"],
        "noise": parsed["noise"],
        "recommendation": "Live from Telegram",
        "category": "study"
    }
# ---------------- USERS ----------------

@app.post("/users", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.UserDB(name=user.name)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@app.get("/users", response_model=list[schemas.User])
def get_users(db: Session = Depends(get_db)):
    return db.query(models.UserDB).all()


# ---------------- TASKS ----------------

@app.post("/tasks", response_model=schemas.Task)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    db_task = models.TaskDB(title=task.title)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


@app.get("/tasks", response_model=list[schemas.Task])
def get_tasks(db: Session = Depends(get_db)):
    return db.query(models.TaskDB).all()


# ---------------- ATRIUM LOGIC ----------------

def generate_recommendation(noise, event):

    if event != "none":
        return "There is an event — go check it out 🎉"

    if noise == "low":
        return "Great time for studying 📚"

    if noise == "medium":
        return "Good for light work ☕"

    return "Too noisy — better relax"


# create a new atrium measurement

@app.post("/atrium-log", response_model=schemas.AtriumLog)
def create_log(
    noise: str = "medium",
    event: str = "none",
    temperature: int = 22,
    db: Session = Depends(get_db)
):

    recommendation = generate_recommendation(noise, event)

    log = models.AtriumLogDB(
        inside_temp=temperature,
        outside_temp=30,
        noise=noise,
        event=event,
        time_of_day="evening",
        recommendation=recommendation
    )

    db.add(log)
    db.commit()
    db.refresh(log)

    return log


# latest atrium info

@app.get("/atrium/latest")
def get_latest(db: Session = Depends(get_db)):

    return db.query(models.AtriumLogDB)\
        .order_by(models.AtriumLogDB.id.desc())\
        .first()


# history

@app.get("/atrium/history")
def get_history(
    limit: Optional[int] = 10,
    noise: Optional[str] = None,
    db: Session = Depends(get_db)
):

    logs = db.query(models.AtriumLogDB).all()

    if noise:
        logs = [log for log in logs if log.noise == noise]

    return logs[:limit]