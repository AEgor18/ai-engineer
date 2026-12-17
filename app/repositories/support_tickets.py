from sqlalchemy.orm import Session

from app.db.models import SupportTicket


def save_ticket(db: Session, thread_id: int, description: str):
    ticket = SupportTicket(thread_id=thread_id, description=description)
    db.add(ticket)
    db.flush()

    return ticket.id
