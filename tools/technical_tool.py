# tools/technical_tool.py

from embeddings.embedder import Embedder


class TechnicalTool:
    """
    Technical support retrieval tool.

    Responsibilities:
    - Load Technical vectorstore
    - Perform semantic search
    - Return technical troubleshooting/support documents
    """

    def __init__(self):
        self.embedder = Embedder()

        self.vectorstore = self.embedder.load_vector_store(
            "vectorstores/technical_db"
        )

    def search(self, query, k=5):
        """
        Performs semantic retrieval on Technical knowledge base.
        """

        results = self.vectorstore.max_marginal_relevance_search(
            query,
            k=k
        )

        return results