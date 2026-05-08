# tools/account_tool.py

from embeddings.embedder import Embedder


class AccountTool:
    """
    Account Management retrieval tool.

    Responsibilities:
    - Load Account Management vectorstore
    - Perform semantic search
    - Return account-related policy/support documents
    """

    def __init__(self):
        self.embedder = Embedder()

        self.vectorstore = self.embedder.load_vector_store(
            "vectorstores/account_management_db"
        )

    def search(self, query, k=5):
        """
        Performs semantic retrieval on Account Management knowledge base.
        """

        results = self.vectorstore.max_marginal_relevance_search(
            query,
            k=k
        )

        return results