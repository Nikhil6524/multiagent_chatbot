# tools/billing_tool.py

from embeddings.embedder import Embedder


class BillingTool:
    """
    Billing domain retrieval tool.

    Responsibilities:
    - Load Billing vectorstore
    - Perform semantic search
    - Return billing-related support documents
    """

    def __init__(self):
        self.embedder = Embedder()

        self.vectorstore = self.embedder.load_vector_store(
            "vectorstores/billing_db"
        )

    def search(self, query, k=5):
        """
        Performs semantic retrieval on Billing knowledge base.
        """

        results = self.vectorstore.max_marginal_relevance_search(
            query,
            k=k
        )

        return results