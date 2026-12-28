from contextlib import ExitStack
from pathlib import Path
import sys
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from orchestrator.swarm import create_swarm


AGENT_FACTORY_NAMES = [
    "coordinator_agent",
    "summarization_agent",
    "translation_agent",
    "grammar_checker_agent",
    "fitness_advisor_agent",
    "code_explainer_agent",
    "coding_agent",
    "question_generation_agent",
    "json_generator_agent",
    "trip_planner_agent",
    "web_search_agent",
    "analysis_agent",
]


def test_create_swarm_registers_specialists_and_entry_point() -> None:
    with ExitStack() as stack:
        factories = {
            name: stack.enter_context(
                patch(f"orchestrator.swarm.{name}")
            )
            for name in AGENT_FACTORY_NAMES
        }
        swarm_factory = stack.enter_context(
            patch("orchestrator.swarm.Swarm")
        )
        for index, factory in enumerate(factories.values()):
            factory.return_value = f"agent-{index}"

        create_swarm()

    nodes = [factory.return_value for factory in factories.values()]
    swarm_factory.assert_called_once_with(
        nodes=nodes,
        max_handoffs=6,
        max_iterations=8,
        execution_timeout=300.0,
        node_timeout=60.0,
        entry_point=factories["coordinator_agent"].return_value,
    )
