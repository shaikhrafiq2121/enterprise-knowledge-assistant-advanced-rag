import streamlit as st

from src.loader import load_documents

from src.vector_store import load_vector_store

from src.hybrid_retriever import (
    HybridRetriever
)

from src.rag_chain import (
    answer_question
)

st.set_page_config(
    page_title="Employee Knowledge Assistant",
    layout="wide"
)

st.title(
    "📘 Employee Knowledge Assistant"
)

if "messages" not in st.session_state:
    st.session_state.messages = []


if st.sidebar.button(
    "Clear Conversation"
):

    st.session_state.messages = []
    st.rerun()


docs = load_documents()

vector_db = load_vector_store()

vector_retriever = vector_db.as_retriever(
    search_kwargs={"k": 8}
)

hybrid = HybridRetriever(
    vector_retriever,
    docs
)

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


query = st.chat_input(
    "Ask HR policy questions..."
)

if query:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": query
        }
    )

    with st.chat_message("user"):
        st.markdown(query)

    answer, sources = answer_question(
        query,
        hybrid
    )

    display_text = answer

    display_text += "\n\n### Sources\n"

    for src in sources:
        display_text += f"- {src}\n"

    with st.chat_message("assistant"):
        st.markdown(display_text)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": display_text
        }
    )
    docs = load_documents()

print(f"Documents Loaded: {len(docs)}")