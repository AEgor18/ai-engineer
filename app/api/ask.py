from fastapi import APIRouter

from app.ai.agent import build_agent
from app.dependencies import LlmDep, SessionDep
from app.schemas.ask import AgentRequest, ChatRequest, ChatResponse
from app.services.chat import get_answer

router = APIRouter()


@router.post("/ask")
def ask(db: SessionDep, llm: LlmDep, payload: ChatRequest):
    response = get_answer(db, payload.question, llm)

    return response


@router.post("/agent")
def agent(llm: LlmDep, payload: AgentRequest):
    agent = build_agent(llm)

    results = agent.invoke(
        {"messages": [("human", payload.question)]},
        config={"configurable": {"thread_id": payload.thread_id}},
    )

    return ChatResponse(answer=results["messages"][-1].text)
