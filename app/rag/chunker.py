import re

from langchain_core.documents import Document


def chunk_documents(documents):
    """
    Split markdown documents into sections based on headings.
    """

    chunks = []

    heading_pattern = r"^##\s+(.+)$"

    for document in documents:

        source = document.metadata.get("source", "unknown")

        text = document.page_content

        sections = re.split(heading_pattern, text, flags=re.MULTILINE)

        if len(sections) <= 1:
            chunks.append(document)
            continue

        introduction = sections[0]

        if introduction.strip():
            chunks.append(
                Document(
                    page_content=introduction.strip(),
                    metadata={
                        "source": source,
                        "heading": "Introduction"
                    }
                )
            )

        for i in range(1, len(sections), 2):

            heading = sections[i].strip()

            content = sections[i + 1].strip()

            chunks.append(
                Document(
                    page_content=content,
                    metadata={
                        "source": source,
                        "heading": heading
                    }
                )
            )

    return chunks