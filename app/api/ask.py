from fastapi import APIRouter

from app.dependencies import LlmDep, SessionDep
from app.schemas.ask import ChatRequest
from app.services.chat import get_answer

router = APIRouter()


@router.post("/ask")
def ask(db: SessionDep, llm: LlmDep, payload: ChatRequest):
    return get_answer(db, payload.question, llm)
