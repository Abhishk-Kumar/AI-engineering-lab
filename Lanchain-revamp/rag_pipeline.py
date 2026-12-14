"""
Building RAG Pipelines
Complete retrieval-augmented generation implementation
"""
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough, RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from langchain_huggingface import HuggingFaceEmbeddings

from dotenv import load_dotenv
from pydantic import BaseModel, Field

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_chroma import Chroma



load_dotenv()

llm=ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

# Sample knowledge base
KNOWLEDGE_BASE = """# LangChain Framework

LangChain is a framework for developing applications powered by language models. It was created by Harrison Chase in October 2022.

## Core Components

1. **Models**: LangChain supports various LLM providers including OpenAI, Anthropic, and local models.

2. **Prompts**: Templates for structuring inputs to language models.

3. **Chains**: Sequences of calls to models and other components.

4. **Agents**: Systems that use LLMs to determine which actions to take.

5. **Memory**: Components for persisting state between chain/agent calls.

## LangGraph

LangGraph is a library for building stateful, multi-actor applications. Key features:
- State management
- Cycles and loops
- Human-in-the-loop
- Persistence

## Pricing

LangChain itself is open source and free. LangSmith (the observability platform) has a free tier and paid plans starting at $39/month.

## Getting Started

Install with: pip install langchain langchain-openai
Create your first chain in under 10 lines of code.
"""
embedding_model=HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def create_knowledgebase():
    # firstly break document so creating splitter here 
    splitter=RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    doc=Document(
        page_content=KNOWLEDGE_BASE,
        metadata={"source": "Langchain_docs.pdf"}
    )
    chunks=splitter.split_documents([doc])
    vector_store=Chroma.from_documents(documents=chunks, embedding=embedding_model, persist_directory="./chromadb")
    return vector_store

def build_basic_rag():
    vector_store=create_knowledgebase()
    retriever=vector_store.as_retriever(search_type="similarity", search_kwargs={"k":3})
    prompt_template=ChatPromptTemplate.from_template(
          """
        Answer the question based only on the following context:

        {context}

        Question: {question}

        Answer:


        Make sure to answer in a concise manner, 
        and if you don't know the answer, just say "I don't know."""
    )
    def prepare_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)
        
    
    rag_chain= {
        "context": (lambda x: x["question"]) |retriever | prepare_docs,
        "question": lambda x: x["question"]
    } | prompt_template | llm | StrOutputParser()

    # testing rag chain 
    questions=[
        "What is LangChain?",
        "Who created LangChain?",
        "What is LangGraph used for?",
    ]

    for question in questions:
        answer_response=rag_chain.invoke({"question":question})
        print(f"\nQuestion: {question}")
        print(f"Answer: {answer_response}")

if __name__ == "__main__":
    build_basic_rag()

