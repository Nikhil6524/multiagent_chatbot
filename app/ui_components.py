import pathlib

import streamlit as st


def load_css():
	css_path = pathlib.Path(__file__).with_name("styles.css")
	if css_path.exists():
		st.markdown(
			f"<style>{css_path.read_text(encoding='utf-8')}</style>",
			unsafe_allow_html=True
		)


def render_header():
	st.markdown(
		"""
		<section class="hero">
			<div class="hero-text">
				<span class="badge">Agentic Customer Routing</span>
				<h1>Support Console</h1>
				<p>Multi-agent triage, retrieval, and validation that turns customer intent into trusted answers.</p>
			</div>
			<div class="hero-card">
				<div class="hero-label">System Status</div>
				<div class="hero-value">Operational</div>
				<div class="hero-sub">Routing, retrieval, and validation online</div>
			</div>
		</section>
		""",
		unsafe_allow_html=True
	)


def render_sidebar_controls():
	with st.sidebar:
		st.markdown("## Console Settings")

		max_retries = st.slider(
			"Max retries",
			min_value=0,
			max_value=4,
			value=st.session_state.get("max_retries", 2),
			help="Maximum retry cycles before returning a fallback response."
		)
		st.session_state.max_retries = max_retries

		if st.button("Clear History", use_container_width=True):
			st.session_state.history = []

		st.markdown("---")
		st.markdown("**Workflow Stages**")
		st.markdown("- Understand intent and domains")
		st.markdown("- Retrieve domain context")
		st.markdown("- Validate answer quality")


def render_result_panels(result):
	understanding = result.get("query_understanding", {})
	retrieval = result.get("retrieval_result", {})
	validation = result.get("validation_result", {})

	st.markdown("### Latest Run")
	col_a, col_b, col_c = st.columns(3)
	col_a.metric("Intent", understanding.get("intent", "-") or "-")
	col_b.metric("Priority", understanding.get("priority", "-") or "-")
	col_c.metric("Retries", result.get("retry_count", 0))

	tabs = st.tabs([
		"Final Response",
		"Understanding",
		"Retrieval",
		"Validation"
	])

	with tabs[0]:
		st.markdown(
			"<div class='response-box'>" +
			result.get("final_response", "") +
			"</div>",
			unsafe_allow_html=True
		)

	with tabs[1]:
		st.json(understanding, expanded=True)

	with tabs[2]:
		retrieved_docs = retrieval.get("retrieved_docs", [])
		st.markdown(f"**Retrieved chunks:** {len(retrieved_docs)}")
		for idx, doc in enumerate(retrieved_docs[:4]):
			with st.expander(f"Chunk {idx + 1}"):
				st.write(doc.page_content)
				st.caption(f"Metadata: {doc.metadata}")

	with tabs[3]:
		st.json(validation, expanded=True)


def render_history():
	if not st.session_state.history:
		return

	st.markdown("### Recent Runs")
	for item in st.session_state.history[1:6]:
		query = item["query"]
		result = item["result"]
		with st.expander(query):
			st.write(result.get("final_response", ""))
