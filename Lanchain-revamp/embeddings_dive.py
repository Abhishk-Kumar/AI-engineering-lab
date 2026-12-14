
# Embed query and documents
from langchain_huggingface import HuggingFaceEmbeddings
from numpy import dot
from numpy.linalg import norm
from langchain_classic.embeddings.cache import CacheBackedEmbeddings
from langchain_classic.storage import LocalFileStore
import tempfile
import numpy as np

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def basic_embeddings():
    # single text
    text = "What is Machine Learning?"
    single_embedding = embeddings.embed_query(text)
    print(f"Vector dimensions: {len(single_embedding)}")
    print(f"First 5 values: {single_embedding[:5]}")
    print(f"Vector norm: {np.linalg.norm(single_embedding):.4f}")


def batch_embeddings():
    text = [
        "What is Machine Learning?",
        "Explain the concept of overfitting in ML.",
        "How does a neural network work?",
    ]

    batch_embedding = embeddings.embed_documents(text)
    for i, emb in enumerate(batch_embedding):
        print(f"Text {i+1} - Vector dimensions: {len(emb)}")
        print(f"Text {i+1} - First 5 values: {emb[:5]}")
        print(f"Text {i+1} - Vector norm: {np.linalg.norm(emb):.4f}")

def similarity_search():
    # Documents
    docs = [
        "Python is a programming language",
        "JavaScript is used for web development",
        "Machine learning enables AI applications",
        "Deep learning uses neural networks",
        "Cats are popular pets",
    ]

    query = "What programming languages exist?"

    # Embed query and documents
    query_vector = embedding_model.embed_query(query)
    docs_vectors = embedding_model.embed_documents(docs)

    # Calculate cosine similarity
    def calculate_similarity(query_vector, doc_vector):
        denominator = norm(query_vector) * norm(doc_vector)

        if denominator == 0:
            return 0.0

        return dot(query_vector, doc_vector) / denominator

    # Calculate similarity for each document
    similarities = [
        calculate_similarity(query_vector, doc_vector)
        for doc_vector in docs_vectors
    ]

    # Sort documents from highest to lowest similarity
    sorted_similarities = sorted(
        zip(docs, similarities),
        key=lambda x: x[1],
        reverse=True,
    )

    # Print ranked results
    print(f"Query: {query}\n")
    print("Ranked by similarity:")

    for doc, score in sorted_similarities:
        print(f"  {score:.4f}: {doc}")


similarity_search()

def cache_backed_embedding():
    

    with tempfile.TemporaryDirectory() as tempdir:
        store=LocalFileStore(root_path=tempdir)

        cached_embeddings = CacheBackedEmbeddings.from_bytes_store(
            underlying_embeddings=embedding_model,
            document_embedding_cache=store,
            namespace="exercise",
        )
        text = "What is Reinforcement Learning?"
       # First call - hits API
        print("First call (API):")
        vectors1 = cached_embeddings.embed_documents([text])
        print(f"  Embedded {len(vectors1)} documents")

        # Second call - from cache
        print("\nSecond call (Cache):")
        vectors2 = cached_embeddings.embed_documents([text])
        print(f"  Embedded {len(vectors2)} documents")

        # Verify same results
        print(f"\nSame vectors: {np.allclose(vectors1[0], vectors2[0])}")

cache_backed_embedding()
