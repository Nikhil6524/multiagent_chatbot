# embeddings/embedder.py

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma


class Embedder:
    """
    Handles:
    - Embedding generation
    - Chroma vectorstore creation
    - Persistent storage
    - Vectorstore loading
    """

    def __init__(self):
        # Lightweight, fast semantic embedding model
        self.embedding_model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

    def create_vector_store(self, documents, persist_directory):
        """
        Creates and stores domain-specific vector database.
        """

        vector_store = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding_model,
            persist_directory=persist_directory
        )

        return vector_store

    def load_vector_store(self, persist_directory):
        """
        Loads existing vectorstore from disk.
        """

        return Chroma(
            persist_directory=persist_directory,
            embedding_function=self.embedding_model
        )