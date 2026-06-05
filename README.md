This is an attempt to create a RAG pipeline . we wil go step by step . 

Step 1 : 

PDFs
 ↓
Chunking
 ↓
Embeddings
 ↓
Chroma
 ↓
Similarity Search

Step 2:

                    User Query
                         |
                         v
                 Hybrid Retriever
                  /            \
                 /              \
        Vector Search        BM25 Search
                 \              /
                  \            /
                   v          v
                    Merge Results
                          |
                          v
                      Reranker
                          |
                          v
                         LLM
                          |
                          v
                      Final Answer
