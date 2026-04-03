from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

def summarizer(state):
    research = state["research"]

    response = llm.invoke(f"Summarize: {research}")

    return {"summary": response.content}