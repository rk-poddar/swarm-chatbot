from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_streamlit_app_loads_query_form() -> None:
    app_path = Path(__file__).resolve().parents[1] / "src" / "streamlit_app.py"
    app = AppTest.from_file(str(app_path)).run()

    assert not app.exception
    assert [element.value for element in app.title] == ["AgentMesh"]
    assert len(app.text_area) == 1
    assert [element.label for element in app.button] == ["Analyze"]
