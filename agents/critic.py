from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

def critic(state):
    summary = state["summary"]

    response = llm.invoke(f"Improve accuracy: {summary}")

    return {"final": response.content}