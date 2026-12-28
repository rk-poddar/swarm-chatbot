from pathlib import Path
import sys
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from orchestrator.swarm import create_swarm


def test_create_swarm_registers_agents_and_execution_limits() -> None:
    agents = [object(), object(), object()]

    with (
        patch("orchestrator.swarm.research_agent", return_value=agents[0]),
        patch("orchestrator.swarm.analysis_agent", return_value=agents[1]),
        patch("orchestrator.swarm.writer_agent", return_value=agents[2]),
        patch("orchestrator.swarm.Swarm") as swarm_factory,
    ):
        create_swarm()

    swarm_factory.assert_called_once_with(
        nodes=agents,
        max_handoffs=2,
        max_iterations=3,
        execution_timeout=300.0,
        node_timeout=60.0,
        entry_point=agents[0],
    )
