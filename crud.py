import models

def create_user(db, name: str):
    user = models.UserDB(name=name)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_users(db):
    return db.query(models.UserDB).all()