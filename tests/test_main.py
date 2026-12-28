import contextlib
import io
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import main


def test_run_swarm_prints_response_and_collaboration_path() -> None:
    result = SimpleNamespace(
        results={
            "researcher": SimpleNamespace(
                result=SimpleNamespace(
                    message={"content": [{"text": "Research notes"}]}
                )
            ),
            "analyst": SimpleNamespace(
                result=SimpleNamespace(
                    message={"content": [{"text": "Executive summary"}]}
                )
            ),
        },
        node_history=[
            SimpleNamespace(node_id="researcher"),
            SimpleNamespace(node_id="analyst"),
        ],
    )
    swarm = Mock(return_value=result)
    output = io.StringIO()

    with patch.object(main, "create_swarm", return_value=swarm):
        with contextlib.redirect_stdout(output):
            returned = main.run_swarm("Analyze Q3 performance")

    assert returned is result
    swarm.assert_called_once_with("Analyze Q3 performance")
    assert "Final result: Executive summary" in output.getvalue()
    assert "['researcher', 'analyst']" in output.getvalue()
