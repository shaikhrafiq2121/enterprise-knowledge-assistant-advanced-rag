from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader
)

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


def load_documents(folder="data"):

    docs = []

    for file in Path(folder).glob("*"):

        if file.suffix == ".pdf":
            docs.extend(
                PyPDFLoader(str(file)).load()
            )

        elif file.suffix == ".docx":
            docs.extend(
                Docx2txtLoader(str(file)).load()
            )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    return chunks