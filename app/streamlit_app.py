import os
import sys
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
	sys.path.insert(0, str(PROJECT_ROOT))

from agents.orchestrator_agent import OrchestratorAgent
from app.dashboard import render_dashboard
from app.ui_components import load_css


@st.cache_resource(show_spinner=False)
def get_agent(api_key, base_url, max_retries):
	return OrchestratorAgent(
		api_key=api_key,
		base_url=base_url,
		max_retries=max_retries
	)


def main():
	st.set_page_config(
		page_title="Support Console",
		page_icon="🛰️",
		layout="wide"
	)

	load_css()
	load_dotenv()

	api_key = os.getenv("OPENROUTER_API_KEY")
	base_url = os.getenv("OPENROUTER_BASE_URL")

	if not api_key or not base_url:
		st.error("Missing OPENROUTER_API_KEY or OPENROUTER_BASE_URL in .env")
		st.stop()

	max_retries = st.session_state.get("max_retries", 2)
	agent = get_agent(api_key, base_url, max_retries)

	render_dashboard(agent)


if __name__ == "__main__":
	main()
