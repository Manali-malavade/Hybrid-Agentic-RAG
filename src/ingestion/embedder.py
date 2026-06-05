from langchain_huggingface import HuggingFaceEmbeddings


class EmbeddingManager:

    def __init__(self,model_name: str = "BAAI/bge-small-en-v1.5"):

        self.embedding_model = HuggingFaceEmbeddings(
            model_name=model_name
        )

        print(f"[INFO] Loaded embedding model: {model_name}")

    def get_embedding_model(self):
        return self.embedding_model