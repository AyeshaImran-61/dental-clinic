from app.rag.loader import load_markdown_documents

docs = load_markdown_documents()

print()

print("Documents Loaded")

print("----------------")

for doc in docs:

    print(doc.metadata)

    print(doc.page_content[:120])

    print()