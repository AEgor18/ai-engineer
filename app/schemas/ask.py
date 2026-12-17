from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str


class AgentRequest(BaseModel):
    question: str
    thread_id: int


class ChatResponse(BaseModel):
    answer: str
    source_ids: list[int] = Field(description="Айди использованных документов")
    needs_human_support: bool = Field(description="Нужна ли помощь поддержки")
