# main.py

import os
from dotenv import load_dotenv

from agents.orchestrator_agent import OrchestratorAgent


def test_orchestrator_agent():
    # Load environment variables
    load_dotenv()

    api_key = os.getenv("OPENROUTER_API_KEY")
    base_url = os.getenv("OPENROUTER_BASE_URL")

    if not api_key or not base_url:
        raise ValueError(
            "Missing OPENROUTER_API_KEY or OPENROUTER_BASE_URL in .env"
        )

    # Initialize orchestrator
    orchestrator = OrchestratorAgent(
        api_key=api_key,
        base_url=base_url,
        max_retries=2
    )

    # Test queries
    test_queries = [
        "How many sick leaves do employees get?",
        "How do I request a refund?",
        "My account is locked after failed login attempts.",
        "I need salary details and refund policy.",
        "My payment failed and I cannot log in.",
        "What are parental leave benefits and why is my account locked?"
    ]

    for query in test_queries:
        print("\n" + "=" * 150)
        print(f"USER QUERY: {query}")

        result = orchestrator.process_query(query)

        # Query understanding
        print("\nQUERY UNDERSTANDING:")
        for key, value in result["query_understanding"].items():
            print(f"{key}: {value}")

        # Retrieval
        print(
            f"\nRETRIEVED DOCUMENT COUNT: "
            f"{len(result['retrieval_result']['retrieved_docs'])}"
        )

        # Validation
        print("\nVALIDATION RESULT:")
        for key, value in result["validation_result"].items():
            print(f"{key}: {value}")

        # Retry info
        print(f"\nRETRY COUNT: {result['retry_count']}")

        # Success
        print(f"SUCCESS: {result['success']}")

        # Final response
        print("\n" + "-" * 150)
        print("FINAL RESPONSE:")
        print(result["final_response"])
        print("-" * 150)


if __name__ == "__main__":
    test_orchestrator_agent()