import streamlit as st

from orchestrator import create_swarm
from utils import extract_response


st.set_page_config(page_title="AgentMesh", layout="centered")
st.title("AgentMesh")
st.caption("Multi-agent financial analysis")

with st.form("analysis_form"):
    query = st.text_area(
        "What would you like the agents to analyze?",
        placeholder=(
            "Compare Q2 and Q3 revenue, costs, and net income. "
            "Include the figures you want analyzed."
        ),
        height=160,
    )
    submitted = st.form_submit_button("Analyze", type="primary")

if submitted:
    if not query.strip():
        st.warning("Enter a question or financial data to analyze.")
    else:
        with st.spinner("Agents are working on your request..."):
            result = create_swarm()(query.strip())

        st.session_state["response"] = extract_response(result)
        st.session_state["collaboration_path"] = [
            getattr(node, "node_id", str(node))
            for node in getattr(result, "node_history", [])
        ]

if "response" in st.session_state:
    st.subheader("Analysis")
    response = st.session_state["response"]
    if response:
        st.markdown(response)
    else:
        st.warning("The agents completed without returning a text response.")

    path = st.session_state.get("collaboration_path", [])
    st.caption(f"Collaboration path: {' -> '.join(path) or 'No agents reported'}")
