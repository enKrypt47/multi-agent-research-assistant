from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

# load FAISS
db = FAISS.load_local("faiss_index", OpenAIEmbeddings(), allow_dangerous_deserialization=True)

def researcher(state):
    query = state["query"]

    docs = db.similarity_search(query, k=2)
    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
    Answer using ONLY this context:
    {context}

    Question: {query}
    """

    response = llm.invoke(prompt)

    return {"research": response.content}