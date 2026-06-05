from rank_bm25 import BM25Okapi


class BM25Retriever:

    def __init__(self, chunks):

        self.chunks = chunks
        
        # extracts the text content from the chunks for BM25 processing
        self.texts = [
            chunk.page_content
            for chunk in chunks
        ]
        
        #tokenize the corpus for BM25
        self.tokenized_corpus = [
            text.lower().split()
            for text in self.texts
        ]

        self.bm25 = BM25Okapi(
            self.tokenized_corpus
        )

        print(f"[INFO] BM25 initialized with " f"{len(self.texts)} chunks.")

    def retrieve(self,query,k=5):

        tokenized_query = (query.lower().split())

        scores = (self.bm25.get_scores(tokenized_query))

        ranked_indices = (scores.argsort()[::-1][:k])

        results = []

        for idx in ranked_indices:

            results.append(self.chunks[idx])

        return results