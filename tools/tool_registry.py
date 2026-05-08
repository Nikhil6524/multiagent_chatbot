# tools/tool_registry.py

from tools.hr_tool import HRTool
from tools.billing_tool import BillingTool
from tools.technical_tool import TechnicalTool
from tools.account_tool import AccountTool
from tools.faq_tool import FAQTool


class ToolRegistry:
    """
    Central registry for all available retrieval tools.

    Responsibilities:
    - Initialize all tools
    - Provide tool access by domain name
    - Enable orchestrator / agents to dynamically call tools
    """

    def __init__(self):
        self.tools = {
            "hr": HRTool(),
            "billing": BillingTool(),
            "technical": TechnicalTool(),
            "account_management": AccountTool(),
            "faq": FAQTool()
        }

    def get_tool(self, domain):
        """
        Returns appropriate tool for requested domain.
        """

        return self.tools.get(domain)

    def available_tools(self):
        """
        Returns all supported domain tools.
        """

        return list(self.tools.keys())