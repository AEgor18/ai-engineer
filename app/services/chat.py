from langchain.chat_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate
from sqlalchemy.orm import Session

from app.ai.prompts import SYSTEM_PROMPT
from app.services.knowledge import get_context


def get_answer(db: Session, question: str, llm: BaseChatModel):
    context = get_context(db, question)

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT),
            ("human", "Контекст: {context}. Вопрос: {question}"),
        ]
    )

    message = prompt.invoke({"context": context, "question": question})

    return llm.invoke(message).text
