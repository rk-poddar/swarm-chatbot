from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_streamlit_app_loads_chat_and_agent_selector() -> None:
    app_path = Path(__file__).resolve().parents[1] / "src" / "streamlit_app.py"
    app = AppTest.from_file(str(app_path)).run()

    assert not app.exception
    assert [element.value for element in app.title] == ["AgentMesh"]
    assert len(app.chat_input) == 1
    assert len(app.selectbox) == 1
    assert [element.label for element in app.button] == ["New conversation"]
