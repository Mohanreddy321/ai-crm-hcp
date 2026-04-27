from database import SessionLocal
from models import Interaction

def log_interaction(data):
    db = SessionLocal()
    obj = Interaction(**data)
    db.add(obj)
    db.commit()
    db.close()
    return {"message": "Saved"}

def get_all():
    db = SessionLocal()
    data = db.query(Interaction).all()
    db.close()
    return [i.__dict__ for i in data]