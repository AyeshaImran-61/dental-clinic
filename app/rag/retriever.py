from app.rag.vector_store import VectorStoreManager


class Retriever:

    def __init__(self):
        self.vector_store = VectorStoreManager()
        self.vector_store.load()

    def retrieve(self, query: str, k: int = 5):
        """
        Retrieve the most relevant knowledge chunks.
        """
        return self.vector_store.similarity_search(query, k=k)