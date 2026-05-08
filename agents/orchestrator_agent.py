# agents/orchestrator_agent.py

from agents.query_understanding_agent import QueryUnderstandingAgent
from agents.retrieval_response_agent import RetrievalResponseAgent
from agents.validation_agent import ValidationAgent


class OrchestratorAgent:
    """
    Main system controller.

    Responsibilities:
    - Accept customer query
    - Coordinate all sub-agents
    - Handle retries
    - Ensure validated final output
    """

    def __init__(self, api_key, base_url, max_retries=2):
        self.query_agent = QueryUnderstandingAgent(
            api_key=api_key,
            base_url=base_url
        )

        self.retrieval_agent = RetrievalResponseAgent(
            api_key=api_key,
            base_url=base_url
        )

        self.validation_agent = ValidationAgent(
            api_key=api_key,
            base_url=base_url
        )

        self.max_retries = max_retries

    def process_query(self, query):
        """
        Full multi-agent execution pipeline.
        """

        retry_count = 0

        # Step 1: Query Understanding
        understanding = self.query_agent.analyze_query(query)

        while retry_count <= self.max_retries:

            # Step 2: Retrieval + Response
            retrieval_result = self.retrieval_agent.generate_response(
                query=query,
                domains=understanding["domains"]
            )

            # Step 3: Validation
            validation_result = self.validation_agent.validate_response(
                query=query,
                context=retrieval_result["context"],
                response=retrieval_result["response"]
            )

            # Step 4: Success check
            if (
                validation_result["valid"]
                and not validation_result["hallucination_detected"]
                and validation_result["quality_score"] >= 7
            ):
                return {
                    "success": True,
                    "query_understanding": understanding,
                    "retrieval_result": retrieval_result,
                    "validation_result": validation_result,
                    "retry_count": retry_count,
                    "final_response": retrieval_result["response"]
                }

            retry_count += 1

        # If retries exhausted
        return {
            "success": False,
            "query_understanding": understanding,
            "retrieval_result": retrieval_result,
            "validation_result": validation_result,
            "retry_count": retry_count,
            "final_response": (
                "I couldn't generate a sufficiently validated response "
                "from the knowledge base."
            )
        }