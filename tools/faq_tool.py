# tools/faq_tool.py

from embeddings.embedder import Embedder


class FAQTool:
    """
    FAQ retrieval tool.

    Responsibilities:
    - Load FAQ vectorstore
    - Perform semantic search
    - Return general support / FAQ responses
    """

    def __init__(self):
        self.embedder = Embedder()

        self.vectorstore = self.embedder.load_vector_store(
            "vectorstores/faq_db"
        )

    def search(self, query, k=5):
        """
        Performs semantic retrieval on FAQ knowledge base.
        """

        results = self.vectorstore.max_marginal_relevance_search(
            query,
            k=k
        )

        return results