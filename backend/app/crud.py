from app.models import Message
from sqlalchemy.orm import Session

def save_message(db: Session, session_id, sender, content):
    msg = Message(
        session_id=session_id,
        sender=sender,
        content=content
    )
    db.add(msg)
    db.commit()
