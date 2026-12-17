from langchain_openai import ChatOpenAI

from src.reranker import rerank

from src.prompts import SYSTEM_PROMPT


llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


def answer_question(
    query,
    hybrid_retriever
):

    candidate_docs = hybrid_retriever.retrieve(
        query
    )

    top_docs = rerank(
        query,
        candidate_docs
    )

    context = "\n\n".join(
        [doc.page_content for doc in top_docs]
    )

    sources = []

    for doc in top_docs:

        source = doc.metadata.get(
            "source",
            "Unknown"
        )

        if source not in sources:
            sources.append(source)

    prompt = f"""
    {SYSTEM_PROMPT}

    Context:
    {context}

    User Question:
    {query}
    """

    response = llm.invoke(prompt)

    return response.content, sources