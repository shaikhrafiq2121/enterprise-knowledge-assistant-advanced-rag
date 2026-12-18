[Employee Knowledge Assistant with Advanced RAG:

Problem Statement 
The Employee Knowledge Assistant is an enterprise-style Retrieval Augmented Generation (RAG) application that enables employees to ask questions about company policies and receive accurate, document-grounded answers.

The solution uses local company documents such as:

Employee Handbook
Leave Policy
Travel Policy
HR Policies
Benefits Documentation
Code of Conduct
Company FAQs
Unlike a basic "Chat with PDF" solution, this project implements:

✅ Hybrid Search (Vector Search + BM25)

✅ Cross-Encoder Reranking

✅ Conversational Memory

✅ Source Citations

✅ Hallucination Mitigation

✅ Streamlit User Interface

Business Problem
In many organizations, employees spend significant time searching through multiple policy documents for information.

Examples:

How many leave days do employees receive?
Can unused leave be carried forward?
What is the travel reimbursement policy?
What is the remote work policy?
This application acts as an AI-powered knowledge assistant that retrieves relevant information from company documents and generates grounded answers.

Key Features
Document Ingestion
Loads documents from a local folder
Supports PDF and DOCX formats
Splits large documents into chunks
Generates embeddings
Stores embeddings in a local vector database
Semantic Search
Uses vector similarity search to identify semantically relevant document chunks.

Example:

User Query:

How many leave days do employees get?
Matches:

Employees receive 20 annual leave days.
even if exact words do not match.

Hybrid Search
Combines:

Vector Search
Embedding similarity search
Semantic understanding
BM25 Search
Keyword matching
Exact term retrieval
Benefits:

Better recall
Better retrieval quality
Reduced missed matches
Reranking
Retrieval returns multiple candidate chunks.

A Cross-Encoder reranker scores each chunk and selects the most relevant ones before sending context to the LLM.

Archetecture Diagram :
 ┌─────────────────────────────────────────────────────┐
 │                 Employee Knowledge Assistant        │
 │                     Advanced RAG System             │
 └─────────────────────────────────────────────────────┘

 ┌───────────────┐
 │ HR Documents  │
 │ Policies PDFs │
 │ Handbook DOCX │
 └───────┬───────┘
         │
         ▼
 ┌─────────────────────┐
 │ Document Processing │
 │ Loader + Chunking   │
 └───────┬─────────────┘
         │
         ▼
 ┌─────────────────────┐
 │ Embedding Model     │
 │ SentenceTransformer │
 └───────┬─────────────┘
         │
         ▼
 ┌─────────────────────┐
 │ ChromaDB Vector DB  │
 └───────┬─────────────┘

         User Question
                │
                ▼
 ┌─────────────────────┐
 │ Conversation Memory │
 └───────┬─────────────┘
         │
         ▼
 ┌─────────────────────┐
 │ Hybrid Retrieval    │
 │ Vector + BM25       │
 └───────┬─────────────┘
         │
         ▼
 ┌─────────────────────┐
 │ Cross Encoder       │
 │ Reranking           │
 └───────┬─────────────┘
         │
         ▼
 ┌─────────────────────┐
 │ Context Builder     │
 └───────┬─────────────┘
         │
         ▼
 ┌─────────────────────┐
 │ LLM                 │
 │ GPT / Ollama        │
 └───────┬─────────────┘
         │
         ▼
 ┌─────────────────────┐
 │ Grounded Response   │
 │ + Source Citations  │
 │ + Hallucination     │
 │   Protection        │
 └───────┬─────────────┘
         │
         ▼
 ┌─────────────────────┐
 │ Streamlit Frontend  │
 └─────────────────────┘

Workflow:

User Query
      ↓
Hybrid Retrieval
      ↓
Candidate Chunks
      ↓
Cross Encoder Reranker
      ↓
Top Relevant Chunks
      ↓
LLM
Conversational Memory
Supports follow-up questions.

Example:

User:

What is the leave policy?
Assistant:

Employees receive 20 annual leave days.
User:

What about carry-forward?
The application understands that "carry-forward" refers to the leave policy discussed earlier.

Source Citations
Every answer includes document references.

Example:

Employees may carry forward up to 5 unused annual leave days.

Sources:
- Leave_Policy.pdf
Hallucination Prevention
The LLM is instructed to:

Answer only using retrieved documents
Avoid unsupported statements
Return a fallback response if information is unavailable
Example:

I could not find this information in the available company documents.

Architecture
Document Processing Pipeline
Documents
    ↓
Document Loader
    ↓
Chunking
    ↓
Embeddings
    ↓
Vector Database
Query Processing Pipeline
User Query
     ↓
Vector Search
     ↓
BM25 Search
     ↓
Hybrid Results
     ↓
Reranking
     ↓
Relevant Context
     ↓
Conversation Memory
     ↓
LLM
     ↓
Grounded Answer
     ↓
Source Citations
Project Structure
employee-knowledge-assistant/
│
├── app.py
├── ingest.py
├── requirements.txt
├── config.json
├── .env
│
├── data/
│   ├── Leave_Policy.pdf
│   ├── Employee_Handbook.pdf
│   └── Travel_Policy.docx
│
├── db/
│
└── src/
    ├── loader.py
    ├── vector_store.py
    ├── hybrid_retriever.py
    ├── reranker.py
    ├── memory.py
    ├── prompts.py
    └── rag_chain.py
Technology Stack
Backend
Python
LangChain
ChromaDB
Rank-BM25
Sentence Transformers
OpenAI / Ollama
Frontend
Streamlit
Retrieval
Vector Search
BM25 Search
Hybrid Retrieval
Reranking
Cross Encoder
MS MARCO MiniLM
Setup Instructions
Clone Repository
git clone <Not Applicable (Project submitted as source code package)
cd employee-knowledge-assistant
Create Virtual Environment
Windows
python -m venv .venv
.venv\Scripts\activate
Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
Install Dependencies
pip install -r requirements.txt
Configure Environment Variables
Create a .env file:

OPENAI_API_KEY=your_api_key
Add Documents
Place company documents inside:

data/
Example:

data/
├── Leave_Policy.pdf
├── Employee_Handbook.pdf
├── Travel_Policy.docx
Build Vector Database
Run:

python ingest.py
Expected Output:

Loading documents...
Generating embeddings...
Vector database created successfully.
Run Application
streamlit run app.py
Application opens at:

http://localhost:8501
Sample Questions
Leave Policy
What is the annual leave entitlement?
Carry Forward
How many unused leave days can be carried forward?
Travel Policy
What is the hotel reimbursement limit?
Remote Work Policy
Can employees work remotely?
Hallucination Handling
The application intentionally refuses to answer questions that are not present in company documents.

Example:

User:

What is the CEO's private phone number?
Response:

I could not find this information in the available company documents.
Future Improvements
Query Expansion
Multi-Query Retrieval
Parent-Child RAG
Knowledge Graph Integration
Feedback Collection
Authentication
Docker Deployment
Azure OpenAI Integration
LangSmith Monitoring
Skills Demonstrated
This project demonstrates:

Python
LangChain
RAG Architecture
Document Loaders
Text Chunking
Embeddings
ChromaDB
Hybrid Search
BM25 Retrieval
Cross-Encoder Reranking
Conversational Memory
Prompt Engineering
Streamlit
Source Citation
Hallucination Mitigation
Enterprise Application Design
Author
Rafiq

Key Design Decisions
Hybrid Retrieval (Vector + BM25)
Combines semantic search and keyword matching to improve retrieval accuracy and document coverage.

Cross-Encoder Reranking
Reranks retrieved chunks to select the most relevant context before passing it to the LLM.

ChromaDB Vector Store
Uses ChromaDB for local, lightweight, and easy-to-manage vector storage.

Conversational Memory
Maintains chat history to support follow-up questions and context-aware responses.

Source Citations
Provides document references with every answer to improve transparency and trust.

Hallucination Mitigation
Restricts responses to retrieved document content and returns a fallback message when information is unavailable.

Local Document-Based Architecture
Uses internal company documents as the sole knowledge source, ensuring privacy and secure access to information.
Refer below stream lit URL to access and test the application 
https://enterprise-knowledge-assistant-advanced-rag-trci6oxrt7giqhg3xu.streamlit.app/ 
Limitations
Answers are limited to information contained in uploaded documents.
OCR is not implemented for scanned PDFs.
Performance depends on document quality.
Vector database is stored locally.
No authentication mechanism.
No multi-user session support.
Employee Knowledge Assistant using Advanced Retrieval Augmented Generation (RAG) for enterprise document intelligence.  ](https://github.com/shaikhrafiq2121/enterprise-knowledge-assistant-advanced-rag)
