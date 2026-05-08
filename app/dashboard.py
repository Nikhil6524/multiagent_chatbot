import streamlit as st

from app.ui_components import (
	render_header,
	render_sidebar_controls,
	render_result_panels,
	render_history
)


def render_dashboard(agent):
	render_header()
	render_sidebar_controls()

	if "history" not in st.session_state:
		st.session_state.history = []

	col_left, col_right = st.columns([1.1, 1.4], gap="large")

	with col_left:
		st.markdown("### Ask Support")
		query = st.text_area(
			"Customer query",
			placeholder="Describe the issue, billing question, or account request...",
			height=140,
			label_visibility="collapsed"
		)

		run = st.button("Run Support Workflow", use_container_width=True)

		st.markdown("#### Quick Samples")
		sample_queries = [
			"How many sick leaves do employees get?",
			"My payment failed and I cannot log in.",
			"I need salary details and refund policy.",
			"My account is locked after failed login attempts.",
			"What are parental leave benefits and why is my account locked?"
		]

		for sample in sample_queries:
			if st.button(sample, use_container_width=True):
				query = sample
				run = True

		if run:
			if not query.strip():
				st.warning("Enter a customer query to run the workflow.")
			else:
				with st.spinner("Routing, retrieving, and validating..."):
					result = agent.process_query(query)

				st.session_state.history.insert(0, {
					"query": query,
					"result": result
				})

	with col_right:
		if st.session_state.history:
			latest = st.session_state.history[0]["result"]
			render_result_panels(latest)
		else:
			st.markdown(
				"<div class='empty-state'>Run a query to view the multi-agent analysis and response.</div>",
				unsafe_allow_html=True
			)

	render_history()
