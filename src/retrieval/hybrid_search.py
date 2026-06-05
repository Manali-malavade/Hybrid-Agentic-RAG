class HybridRetriever:

    def __init__(self,vector_retriever,bm25_retriever):

        self.vector_retriever = vector_retriever

        self.bm25_retriever = bm25_retriever
        

    def retrieve(self, query, k=5 ):

        vector_results = (
            self.vector_retriever
            .similarity_search(query, k=k)
        )

        bm25_results = (
            self.bm25_retriever
            .retrieve(query, k=k)
        )

        merged = {}

        for doc in vector_results:

            merged[
                doc.page_content
            ] = doc

        for doc in bm25_results:

            merged[
                doc.page_content
            ] = doc

        return list(
            merged.values()
        )