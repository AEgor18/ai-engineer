from fastapi import APIRouter
from fastapi.sse import EventSourceResponse, ServerSentEvent
from langfuse.langchain import CallbackHandler

from app.ai.agent import build_agent
from app.ai.workflow import build_workflow
from app.dependencies import LlmDep, SessionDep
from app.schemas.ask import AgentRequest, ChatRequest, WorkflowAnswer
from app.services.chat import get_answer

router = APIRouter()
langfuse_handler = CallbackHandler()


@router.post("/ask")
def ask(db: SessionDep, llm: LlmDep, payload: ChatRequest):
    response = get_answer(db, payload.question, llm)

    return response


@router.post("/ask/stream", response_class=EventSourceResponse)
def ask_stream(db: SessionDep, llm: LlmDep, payload: ChatRequest):
    for text in get_answer(db, payload.question, llm):
        yield ServerSentEvent(data=text)

    yield ServerSentEvent(event="done", data="done")


@router.post("/agent")
def agent(llm: LlmDep, payload: AgentRequest):
    agent = build_agent(llm)

    results = agent.invoke(
        {"messages": [("human", payload.question)]},
        config={
            "configurable": {"thread_id": payload.thread_id},
            "callbacks": [langfuse_handler],
        },
    )

    return results["structured_response"]


@router.post("/workflow")
def workflow(llm: LlmDep, db: SessionDep, payload: ChatRequest):
    workflow = build_workflow(db, llm)
    result = workflow.invoke({"question": payload.question})

    return WorkflowAnswer(answer=result["answer"], category=result["category"])
