from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from app.rag.embeddings import EmbeddingService


class VectorStoreManager:
    """
    Handles creating, saving, loading, and searching the FAISS vector database.
    """

    INDEX_PATH = Path("vector_store/faiss_index")

    def __init__(self):
        self.vector_store = None

    def build(self, documents: list[Document]):
        """
        Build a FAISS vector store from documents.
        """
        self.vector_store = FAISS.from_documents(
            documents,
            EmbeddingService()
        )

    def save(self):
        """
        Save the FAISS index.
        """
        if self.vector_store is None:
            raise ValueError("Vector store has not been built.")

        self.vector_store.save_local(str(self.INDEX_PATH))

    def load(self):
        """
        Load an existing FAISS index.
        """
        self.vector_store = FAISS.load_local(
            str(self.INDEX_PATH),
            EmbeddingService(),
            allow_dangerous_deserialization=True
        )

    def similarity_search(self, query, k=3):
        """
        Retrieve the most relevant chunks.
        """
        return self.vector_store.similarity_search(query, k=k)