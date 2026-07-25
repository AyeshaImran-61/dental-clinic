from app.rag.loader import load_markdown_documents
from app.rag.chunker import chunk_documents
from app.rag.vector_store import VectorStoreManager

docs = load_markdown_documents()
chunks = chunk_documents(docs)

manager = VectorStoreManager()

manager.build(chunks)

manager.save()

print("Vector Store Built Successfully")