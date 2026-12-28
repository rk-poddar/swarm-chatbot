from pathlib import Path
import sys
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from utils import extract_response


def test_extract_response_returns_nonempty_text_blocks() -> None:
    result = SimpleNamespace(
        message={
            "content": [
                {"text": "Research summary"},
                {"toolUse": {"name": "lookup"}},
                {"text": "  "},
                {"text": "Financial analysis"},
            ]
        }
    )

    assert extract_response(result) == "Research summary\nFinancial analysis"


def test_extract_response_uses_last_agent_result_in_swarm() -> None:
    result = SimpleNamespace(
        results={
            "researcher": SimpleNamespace(
                result=SimpleNamespace(
                    message={"content": [{"text": "Research notes"}]}
                )
            ),
            "analyst": SimpleNamespace(
                result=SimpleNamespace(
                    message={"content": [{"text": "Analysis"}]}
                )
            ),
        },
        node_history=[
            SimpleNamespace(node_id="researcher"),
            SimpleNamespace(node_id="analyst"),
        ],
    )

    assert extract_response(result) == "Analysis"


def test_extract_response_removes_thinking_block() -> None:
    result = SimpleNamespace(
        message={
            "content": [
                {
                    "text": (
                        "<thinking>Private reasoning.</thinking>\n"
                        "Here is the final answer."
                    )
                }
            ]
        }
    )

    assert extract_response(result) == "Here is the final answer."


def test_extract_response_removes_unclosed_thinking_block() -> None:
    result = SimpleNamespace(
        message={
            "content": [
                {"text": "Visible answer.\n<thinking>Private reasoning"}
            ]
        }
    )

    assert extract_response(result) == "Visible answer."
