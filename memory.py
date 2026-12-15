from langchain.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.docstore.document import Document

# Free embeddings (no API key required)
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

documents = []

def save_user_preference(text):
    global documents
    documents.append(Document(page_content=text))

def build_vector_db():
    return FAISS.from_documents(documents, embeddings)

def retrieve_memory(vector_db, query):
    docs = vector_db.similarity_search(query)
    return [doc.page_content for doc in docs]
