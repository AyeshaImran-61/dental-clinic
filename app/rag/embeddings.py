from langchain_core.embeddings import Embeddings
from app.core.gemini_client import client


class EmbeddingService(Embeddings):

    MODEL = "gemini-embedding-001"

    def embed_documents(self, texts):

        response = client.models.embed_content(
            model=self.MODEL,
            contents=texts
        )

        return [item.values for item in response.embeddings]

    def embed_query(self, text):

        response = client.models.embed_content(
            model=self.MODEL,
            contents=text
        )

        return response.embeddings[0].values