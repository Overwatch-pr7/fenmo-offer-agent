from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.docstore.document import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()

def build_vector_db(name: str, chunks: list):
    embeddings = OpenAIEmbeddings()
    docs = [Document(page_content=chunk) for chunk in chunks]

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    split_docs = text_splitter.split_documents(docs)

    db = FAISS.from_documents(split_docs, embedding=embeddings)
    db.save_local(f".faiss/{name}")  # Saves index for later reuse
    return db

def load_vector_db(name: str):
    embeddings = OpenAIEmbeddings()
    return FAISS.load_local(f".faiss/{name}", embeddings, allow_dangerous_deserialization=True)
