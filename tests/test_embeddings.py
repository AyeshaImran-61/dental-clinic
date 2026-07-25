from app.rag.embeddings import EmbeddingService

text = "What are your clinic timings?"

embedding = EmbeddingService.embed_text(text)

print()

print("Embedding Length:")

print(len(embedding))

print()

print("First 10 Values:")

print(embedding[:10])