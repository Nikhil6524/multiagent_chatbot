# agents/retrieval_response_agent.py

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

from agents.prompt_templates import RETRIEVAL_RESPONSE_PROMPT
from tools.tool_registry import ToolRegistry


class RetrievalResponseAgent:
    """
    Retrieval + Response Generation Agent

    Responsibilities:
    - Receive routed domains
    - Invoke proper retrieval tools
    - Retrieve relevant knowledge chunks
    - Merge multi-domain context
    - Generate grounded professional response
    """

    def __init__(self, api_key, base_url):
        self.llm = ChatOpenAI(
            temperature=0,
            openai_api_key=api_key,
            openai_api_base=base_url,
            model="nvidia/nemotron-3-nano-30b-a3b:free"
        )

        self.prompt = PromptTemplate(
            input_variables=["context", "query"],
            template=RETRIEVAL_RESPONSE_PROMPT
        )

        self.chain = self.prompt | self.llm

        self.tool_registry = ToolRegistry()

    def retrieve_documents(self, query, domains, k=5):
        """
        Uses appropriate domain tools to retrieve relevant chunks.
        """

        all_results = []

        for domain in domains:
            tool = self.tool_registry.get_tool(domain)

            if tool:
                domain_results = tool.search(
                    query=query,
                    k=k
                )

                all_results.extend(domain_results)

        return all_results

    def build_context(self, retrieved_docs):
        """
        Merges retrieved chunks into structured context.
        """

        context_blocks = []

        for doc in retrieved_docs:
            domain = doc.metadata.get("domain", "unknown")
            source = doc.metadata.get("source_file", "unknown")

            block = (
                f"[DOMAIN: {domain.upper()} | SOURCE: {source}]\n"
                f"{doc.page_content}"
            )

            context_blocks.append(block)

        return "\n\n".join(context_blocks)

    def generate_response(self, query, domains):
        """
        Full retrieval + generation pipeline.
        """

        retrieved_docs = self.retrieve_documents(
            query=query,
            domains=domains
        )

        context = self.build_context(retrieved_docs)

        response = self.chain.invoke({
            "context": context,
            "query": query
        })

        final_response = (
            response.content
            if hasattr(response, "content")
            else str(response)
        )

        return {
            "retrieved_docs": retrieved_docs,
            "context": context,
            "response": final_response
        }