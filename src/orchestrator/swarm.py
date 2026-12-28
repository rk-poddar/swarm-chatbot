from strands.multiagent import Swarm

from agents import analysis_agent, research_agent, writer_agent


def create_swarm() -> Swarm:
    return Swarm(
        nodes=[
            research_agent(),
            analysis_agent(),
            writer_agent(),
        ],
        max_handoffs=2,
        max_iterations=3,
        execution_timeout=300.0,
        node_timeout=60.0,
        entry_point=research_agent(),
    )
