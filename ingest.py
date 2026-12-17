from src.loader import load_documents
from src.vector_store import create_vector_store

chunks = load_documents()

create_vector_store(chunks)

print("Vector Database Created Successfully")