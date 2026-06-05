import sys
from pathlib import Path

# Ensure repo root is on sys.path when running this script directly.
repo_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(repo_root))

from src.ingestion.loader import load_all_documents
from src.ingestion.chunker import DocumentChunker
from src.ingestion.embedder import EmbeddingManager
from src.retrieval.vector_search import VectorStoreManager
from src.retrieval.retriever import RetrieverManager


# Step 1
data_path = "data"
documents = load_all_documents(data_path)

# Step 2
chunker = DocumentChunker()

chunks = chunker.chunk_documents(
    documents
)

# Step 3
embedding_manager = EmbeddingManager()

embedding_model = (
    embedding_manager
    .get_embedding_model()
)

# Step 4
vector_manager = VectorStoreManager()

vectordb = (
    vector_manager
    .create_vector_store(
        chunks,
        embedding_model
    )
)

# Step 5
retriever = RetrieverManager(
    vectordb
)

query = "What are the Spark tuning recommendations?"

results = retriever.retrieve(
    query
)

retriever.print_results(
    results
)