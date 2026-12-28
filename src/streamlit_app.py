import streamlit as st

from orchestrator import create_swarm
from utils import extract_response


SPECIALIST_OPTIONS = {
    "Automatic (Swarm)": "",
    "Summarization": "summarization",
    "Translation to Maithili": "translation",
    "Grammar checker": "grammar_checker",
    "Fitness advisor": "fitness_advisor",
    "Code explainer": "code_explainer",
    "Coding assistant": "coding",
    "Question generator": "question_generation",
    "JSON generator": "json_generator",
    "Trip planner": "trip_planner",
    "Web search": "web_search",
    "Financial analysis": "analyst",
}


st.set_page_config(page_title="AgentMesh", layout="centered")
st.title("AgentMesh")
st.caption("A specialist-agent chat powered by Strands Swarm")
st.session_state.setdefault("messages", [])

with st.sidebar:
    st.subheader("Agent routing")
    selected_specialist = st.selectbox(
        "Preferred specialist",
        options=list(SPECIALIST_OPTIONS),
        help="Automatic routing lets the Swarm choose a specialist.",
    )
    if st.button("New conversation"):
        st.session_state["messages"] = []
        st.rerun()

for message in st.session_state["messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("path"):
            st.caption(f"Agent path: {' -> '.join(message['path'])}")

prompt = st.chat_input("Ask a question or provide information to work with")
if prompt and prompt.strip():
    history = st.session_state["messages"][-10:]
    conversation = "\n".join(
        f"{message['role']}: {message['content']}" for message in history
    )
    preferred_agent = SPECIALIST_OPTIONS[selected_specialist]
    request_parts = []
    if preferred_agent:
        request_parts.append(
            f"User-selected specialist: {preferred_agent}. Route to this "
            "specialist first unless another agent is required."
        )
    if conversation:
        request_parts.append(f"Recent conversation:\n{conversation}")
    request_parts.append(f"Current user request:\n{prompt.strip()}")
    swarm_request = "\n\n".join(request_parts)

    st.session_state["messages"].append(
        {"role": "user", "content": prompt.strip()}
    )
    with st.chat_message("user"):
        st.markdown(prompt.strip())

    with st.chat_message("assistant"):
        with st.spinner("The Swarm is working..."):
            result = create_swarm()(swarm_request)
        response = extract_response(result)
        path = [
            getattr(node, "node_id", str(node))
            for node in getattr(result, "node_history", [])
        ]
        if response:
            st.markdown(response)
        else:
            st.warning("The agents completed without returning a text response.")
        if path:
            st.caption(f"Agent path: {' -> '.join(path)}")

    st.session_state["messages"].append(
        {"role": "assistant", "content": response, "path": path}
    )
