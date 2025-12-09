from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserRead

def getUsers(db: Session, offset: int = 0, limit: int = 10):
    users = db.query(User).offset(offset).limit(limit).all()
    return users


