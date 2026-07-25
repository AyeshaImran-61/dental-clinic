from app.rag.loader import load_markdown_documents
from app.rag.chunker import chunk_documents

documents = load_markdown_documents()

chunks = chunk_documents(documents)

print(f"\nTotal Chunks: {len(chunks)}\n")

for chunk in chunks:

    print("=" * 60)

    print("SOURCE :", chunk.metadata["source"])

    print("HEADING:", chunk.metadata["heading"])

    print()

    print(chunk.page_content[:200])

    print()