from langchain_chroma import Chroma


class VectorStoreManager:

    def __init__(self,persist_directory: str = "vector_store"):
        self.persist_directory = persist_directory

    def create_vector_store(self, chunks, embedding_model):
        vectordb = Chroma.from_documents(
            documents=chunks,
            embedding=embedding_model,
            persist_directory=self.persist_directory
        )

        print(f"[INFO] Created vector store with " f"{len(chunks)} chunks.")

        return vectordb

    def load_vector_store(self, embedding_model):

        vectordb = Chroma(
            persist_directory=self.persist_directory,
            embedding_function=embedding_model
        )

        print("[INFO] Loaded existing vector store.")

        return vectordb