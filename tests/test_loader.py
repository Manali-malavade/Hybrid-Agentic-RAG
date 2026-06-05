import sys
from pathlib import Path

# Ensure repo root is on sys.path when running this script directly.
repo_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(repo_root))

from src.ingestion.loader import load_all_documents

if __name__ == "__main__":
    data_path = "data"
    documents = load_all_documents(data_path)
    print(f"Total documents loaded: {len(documents)}")