# agents/validation_agent.py

import json
import re
import ast

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

from agents.prompt_templates import VALIDATION_PROMPT


class ValidationAgent:
    """
    Validation Agent

    Responsibilities:
    - Detect hallucinations
    - Verify context alignment
    - Assess response completeness
    - Score quality
    - Approve or reject response
    """

    def __init__(self, api_key, base_url):
        self.llm = ChatOpenAI(
            temperature=0,
            openai_api_key=api_key,
            openai_api_base=base_url,
            model="nvidia/nemotron-3-nano-30b-a3b:free"
        )

        self.prompt = PromptTemplate(
            input_variables=["context", "query", "response"],
            template=VALIDATION_PROMPT
        )

        self.chain = self.prompt | self.llm

    def validate_response(self, query, context, response):
        """
        Validates generated support response.
        """

        raw_output = self.chain.invoke({
            "context": context,
            "query": query,
            "response": response
        })

        response_text = (
            raw_output.content
            if hasattr(raw_output, "content")
            else str(raw_output)
        )

        parsed = self._parse_validation_output(response_text)

        if parsed is None:
            return self._default_validation()

        return parsed

    def _parse_validation_output(self, response_text):
        payload = self._extract_payload(response_text)

        if not payload:
            return None

        for parser in (json.loads, ast.literal_eval):
            try:
                parsed = parser(payload)

                if self._is_valid_schema(parsed):
                    return parsed

            except Exception:
                continue

        return None

    def _extract_payload(self, response_text):
        match = re.search(r"\{.*\}", response_text, re.DOTALL)

        if match:
            return match.group(0)

        return None

    def _is_valid_schema(self, parsed):
        required = {
            "valid",
            "hallucination_detected",
            "quality_score",
            "reasoning"
        }

        return (
            isinstance(parsed, dict)
            and required.issubset(parsed.keys())
        )

    def _default_validation(self):
        return {
            "valid": False,
            "hallucination_detected": True,
            "quality_score": 3,
            "reasoning": "Validation parsing failed."
        }