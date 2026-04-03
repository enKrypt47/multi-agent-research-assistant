from langchain_community.document_loaders import DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from vector_store import create_vector_store

loader = DirectoryLoader("data")
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(docs)

print("Loaded chunks:", len(chunks))

create_vector_store(chunks)
print("FAISS index created")