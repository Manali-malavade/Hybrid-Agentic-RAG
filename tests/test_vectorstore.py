import sys
from pathlib import Path

# Ensure repo root is on sys.path when running this script directly.
repo_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(repo_root))

from typing import List, Any
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import numpy as np
from src.ingestion.loader import load_all_documents
from src.retrieval.vector_search import create_vector_store
from src.ingestion.embedder import EmbeddingPipeline


if __name__ == "__main__":
    # Load documents and create embeddings
    docs = load_all_documents("data")
    emb_pipe = EmbeddingPipeline()
    chunks = emb_pipe.chunk_documents(docs)
    embeddings = emb_pipe.embed_chunks(chunks)

    # Create vector store
    vectordb = create_vector_store(chunks, embeddings)
    print("[INFO] Vector store created and persisted.")