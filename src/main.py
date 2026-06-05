import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(repo_root))

from src.ingestion.loader import load_all_documents
from src.ingestion.chunker import DocumentChunker
from src.ingestion.embedder import EmbeddingManager
from src.retrieval.vector_search import VectorStoreManager
from src.retrieval.bm25_search import BM25Retriever
from src.retrieval.hybrid_search import HybridRetriever
from src.retrieval.reranker import Reranker
from src.llm.llm_service import LLMService

# Load documents and create the retrievers once when main starts.
data_path = repo_root / "data"
documents = load_all_documents(str(data_path))

chunker = DocumentChunker()
chunks = chunker.chunk_documents(documents)

embedding_manager = EmbeddingManager()
embedding_model = embedding_manager.get_embedding_model()

vector_manager = VectorStoreManager(
    persist_directory=str(repo_root / "vector_store")
)
vector_store_path = Path(vector_manager.persist_directory)
if vector_store_path.exists():
    vectordb = vector_manager.load_vector_store(embedding_model)
else:
    vectordb = vector_manager.create_vector_store(chunks, embedding_model)

bm25 = BM25Retriever(chunks)
hybrid = HybridRetriever(vectordb, bm25)
reranker = Reranker()
llm = LLMService()

query = input(
    "\nAsk a question: "
)

retrieved_docs = hybrid.retrieve(query)

reranked_docs = reranker.rerank(
    query,
    retrieved_docs
)

answer = llm.generate_answer(
    query,
    reranked_docs
)

print("\nANSWER:\n")
print(answer)