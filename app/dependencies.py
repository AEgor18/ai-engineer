from typing import Annotated

from fastapi import Depends
from langchain.chat_models import BaseChatModel
from sqlalchemy.orm import Session

from app.ai.llm import get_llm
from app.db.session import get_db

LlmDep = Annotated[BaseChatModel, Depends(get_llm)]
SessionDep = Annotated[Session, Depends(get_db)]
