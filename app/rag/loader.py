from pathlib import Path
from langchain_community.document_loaders import TextLoader

KNOWLEDGE_BASE = Path("knowledge_base")


def load_markdown_documents():

    documents = []

    markdown_files = KNOWLEDGE_BASE.glob("*.md")

    for file in markdown_files:

        loader = TextLoader(str(file), encoding="utf-8")

        docs = loader.load()

        for doc in docs:

            doc.metadata["source"] = file.name

            documents.append(doc)

    return documents