import sys
from pathlib import Path

# Ensure repo root is on sys.path when running this script directly.
repo_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(repo_root))

from src.ingestion.loader import load_all_documents
from src.ingestion.chunker import DocumentChunker
from src.retrieval.bm25_search import BM25Retriever
from src.retrieval.hybrid_search import HybridRetriever
from src.ingestion.embedder import EmbeddingManager
from src.retrieval.vector_search import VectorStoreManager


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
vectordb = vector_manager.load_vector_store(embedding_model)

bm25 = BM25Retriever(chunks)

hybrid = HybridRetriever(
    vectordb,
    bm25
)

results = hybrid.retrieve(
    "What is a SEV1 incident?"
)

for r in results:
    print(r.page_content)