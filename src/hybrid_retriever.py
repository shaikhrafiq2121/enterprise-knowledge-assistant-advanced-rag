from langchain_community.retrievers import BM25Retriever


class HybridRetriever:

    def __init__(
        self,
        vector_retriever,
        documents
    ):
        self.vector_retriever = vector_retriever

        self.bm25 = BM25Retriever.from_documents(
            documents
        )

        self.bm25.k = 8

    def retrieve(self, query):

        vector_docs = self.vector_retriever.invoke(
            query
        )

        keyword_docs = self.bm25.invoke(
            query
        )

        all_docs = vector_docs + keyword_docs

        unique = {}

        for doc in all_docs:
            unique[doc.page_content] = doc

        return list(unique.values())