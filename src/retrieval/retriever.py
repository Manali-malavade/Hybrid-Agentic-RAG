class RetrieverManager:

    def __init__(
        self,
        vectordb,
        k: int = 5
    ):

        self.vectordb = vectordb
        self.k = k

    def retrieve(
        self,
        query: str
    ):

        results = self.vectordb.similarity_search(
            query,
            k=self.k
        )

        return results

    def print_results(
        self,
        results
    ):

        print("\n========================")
        print("RETRIEVAL RESULTS")
        print("========================\n")

        for i, doc in enumerate(results, start=1):

            print(f"\nResult #{i}")

            print("-" * 50)

            print(doc.page_content[:500])

            print("\nMetadata:")
            print(doc.metadata)

            print("-" * 50)