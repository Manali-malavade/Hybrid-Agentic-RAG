import sys
from src.ingestion.loader import load_pdf


def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/print_loader_output.py path/to/file.pdf")
        sys.exit(1)
    path = sys.argv[1]
    docs = load_pdf(path)
    print(f"Loaded {len(docs)} documents")
    for i, d in enumerate(docs[:5]):
        print(f"--- Document {i} (source={d.metadata.get('source')}) ---")
        content = d.page_content
        if content:
            print(content[:1000])
        else:
            print("(empty content)")


if __name__ == "__main__":
    main()
