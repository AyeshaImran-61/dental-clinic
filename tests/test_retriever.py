from app.rag.retriever import Retriever

retriever = Retriever()

query = "What are the clinic opening hours?"

results = retriever.retrieve(query)

print("\nRetrieved Chunks\n")

for i, doc in enumerate(results, start=1):

    print("=" * 60)

    print(f"Result {i}")

    print("Source :", doc.metadata.get("source"))

    print("Heading:", doc.metadata.get("heading"))

    print()

    print(doc.page_content)

    print()