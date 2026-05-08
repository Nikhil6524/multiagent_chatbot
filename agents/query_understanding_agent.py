# agents/query_understanding_agent.py

import ast
import json
import re

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

from agents.prompt_templates import QUERY_UNDERSTANDING_PROMPT


class QueryUnderstandingAgent:
    """
    Intent + Routing + Priority + Ambiguity Agent

    Responsibilities:
    - Understand customer query
    - Determine domains
    - Detect complexity
    - Assign priority
    - Flag ambiguity
    """

    def __init__(self, api_key, base_url):
        self.llm = ChatOpenAI(
            temperature=0,
            openai_api_key=api_key,
            openai_api_base=base_url,
            model="nvidia/nemotron-3-nano-30b-a3b:free"
        )

        self.prompt = PromptTemplate(
            input_variables=["query"],
            template=QUERY_UNDERSTANDING_PROMPT + "\n\nCustomer Query:\n{query}\n"
        )

        self.chain = self.prompt | self.llm

    def analyze_query(self, query):
        """
        Returns structured routing analysis.
        """

        response = self.chain.invoke({"query": query})
        response_text = response.content if hasattr(response, "content") else str(response)

        parsed_response = self._parse_response(response_text)
        if parsed_response is None:
            return self._default_response()

        return parsed_response

    def _parse_response(self, response_text):
        parsed = self._parse_structured(response_text)
        if parsed is not None:
            return parsed

        parsed = self._parse_fallback(response_text)
        return parsed

    def _parse_structured(self, response_text):
        payload = self._extract_payload(response_text)
        if not payload:
            return None

        for parser in (json.loads, ast.literal_eval):
            try:
                parsed = parser(payload)
                normalized = self._normalize_result(parsed)
                if normalized is not None:
                    return normalized
            except Exception:
                continue

        return None

    def _extract_payload(self, response_text):
        match = re.search(r"\{.*\}", response_text, re.DOTALL)
        if match:
            return match.group(0)
        return None

    def _parse_fallback(self, response):
        parsed = {}
        for line in response.splitlines():
            if ":" not in line:
                continue
            key, value = line.split(":", 1)
            key = key.strip().lower()
            value = value.strip()

            if key in {"intent", "priority", "reasoning"}:
                parsed[key] = value
            elif key == "domains":
                try:
                    parsed[key] = ast.literal_eval(value)
                except Exception:
                    parsed[key] = [
                        item.strip(" \"'")
                        for item in value.strip("[]").split(",")
                        if item.strip()
                    ]
            elif key == "ambiguous":
                lowered = value.lower()
                if lowered in {"true", "false"}:
                    parsed[key] = lowered == "true"

        normalized = self._normalize_result(parsed)
        if normalized is None:
            return None

        return normalized

    def _normalize_result(self, parsed):
        if not isinstance(parsed, dict):
            return None

        normalized = {str(key).strip().lower(): value for key, value in parsed.items()}

        domains = normalized.get("domains")
        if isinstance(domains, str):
            normalized["domains"] = [
                item.strip(" \"'")
                for item in domains.split(",")
                if item.strip()
            ]

        ambiguous = normalized.get("ambiguous")
        if isinstance(ambiguous, str):
            lowered = ambiguous.strip().lower()
            if lowered in {"true", "false"}:
                normalized["ambiguous"] = lowered == "true"

        required = {"intent", "domains", "priority", "ambiguous", "reasoning"}
        if not required.issubset(normalized):
            return None

        return normalized

    def _default_response(self):
        return {
            "intent": "unknown",
            "domains": ["faq"],
            "priority": "medium",
            "ambiguous": True,
            "reasoning": "Failed to parse query understanding output."
        }