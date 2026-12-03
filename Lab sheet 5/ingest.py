
import os
import hashlib

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma


# Project settings
DOCUMENTS_FOLDER = "documents"
CHROMA_FOLDER = "chroma_db"

COLLECTION_NAME = "university_documents"


# Embedding model
embeddings = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)


# Text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=120
)


def get_vectorstore():

    return Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_FOLDER,
        embedding_function=embeddings
    )


def load_pdf_documents():

    documents = []

    os.makedirs(DOCUMENTS_FOLDER, exist_ok=True)

    for filename in os.listdir(DOCUMENTS_FOLDER):

        if not filename.lower().endswith(".pdf"):
            continue

        file_path = os.path.join(
            DOCUMENTS_FOLDER,
            filename
        )

        loader = PyMuPDFLoader(file_path)

        pages = loader.load()

        for page in pages:

            page.metadata["filename"] = filename

        documents.extend(pages)

    return documents


def ingest_documents():

    pages = load_pdf_documents()

    if not pages:
        print("No PDF documents found.")
        return

    chunks = text_splitter.split_documents(pages)

    vectorstore = get_vectorstore()

    # Generate stable IDs for document chunks
    existing = vectorstore.get(include=[])

    existing_ids = set(existing["ids"])

    new_documents = []
    new_ids = []

    for chunk in chunks:

        unique_text = (
            chunk.metadata.get("filename", "")
            + str(chunk.metadata.get("page", 0))
            + chunk.page_content
        )

        chunk_id = hashlib.sha256(
            unique_text.encode("utf-8")
        ).hexdigest()

        if chunk_id not in existing_ids:

            new_documents.append(chunk)
            new_ids.append(chunk_id)

    if new_documents:

        vectorstore.add_documents(
            documents=new_documents,
            ids=new_ids
        )

        print(
            f"Added {len(new_documents)} new chunks."
        )

    else:

        print("All documents are already indexed.")

    print("Document ingestion completed.")


if __name__ == "__main__":

    ingest_documents()
