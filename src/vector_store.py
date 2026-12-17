from dotenv import load_dotenv

load_dotenv()
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma


def create_vector_store(chunks):

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    vectordb = Chroma.from_documents(
        chunks,
        embedding=embeddings,
        persist_directory="./db/chroma_db"
    )

    return vectordb


def load_vector_store():

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    vectordb = Chroma(
        persist_directory="./db/chroma_db",
        embedding_function=embeddings
    )

    return vectordb