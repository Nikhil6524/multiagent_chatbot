# tools/hr_tool.py

from embeddings.embedder import Embedder


class HRTool:
    """
    HR domain retrieval tool.
    
    Responsibilities:
    - Load HR vectorstore
    - Perform semantic search
    - Return relevant HR documents
    """

    def __init__(self):
        self.embedder = Embedder()

        self.vectorstore = self.embedder.load_vector_store(
            "vectorstores/hr_db"
        )

    def search(self, query, k=5):
        """
        Performs semantic retrieval on HR knowledge base.
        """

        results = self.vectorstore.max_marginal_relevance_search(
            query,
            k=k
        )

        return results