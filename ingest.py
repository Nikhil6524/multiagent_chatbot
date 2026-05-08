# ingest.py

from loaders.document_loader import DocumentLoader
from embeddings.embedder import Embedder


def ingest_all_domains():
    """
    Loads all domain documents,
    chunks them,
    embeds them,
    and stores them into separate Chroma vectorstores.
    """

    loader = DocumentLoader(
        chunk_size=500,
        chunk_overlap=100
    )

    embedder = Embedder()

    domains = {
        "hr": {
            "data_path": "data/hr_docs",
            "vectorstore_path": "vectorstores/hr_db"
        },
        "billing": {
            "data_path": "data/billing_docs",
            "vectorstore_path": "vectorstores/billing_db"
        },
        "technical": {
            "data_path": "data/Tech_docs",
            "vectorstore_path": "vectorstores/technical_db"
        },
        "account_management": {
            "data_path": "data/account_management_docs",
            "vectorstore_path": "vectorstores/account_management_db"
        },
        "faq": {
            "data_path": "data/faq_docs",
            "vectorstore_path": "vectorstores/faq_db"
        }
    }

    for domain, paths in domains.items():
        print(f"\nProcessing domain: {domain.upper()}")

        docs = loader.process_domain(
            paths["data_path"],
            domain
        )

        print(f"Loaded {len(docs)} chunks.")

        embedder.create_vector_store(
            documents=docs,
            persist_directory=paths["vectorstore_path"]
        )

        print(
            f"{domain.upper()} vector store created successfully!"
        )


if __name__ == "__main__":
    ingest_all_domains()