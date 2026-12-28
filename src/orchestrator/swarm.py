from strands.multiagent import Swarm

from agents import (
    analysis_agent,
    code_explainer_agent,
    coding_agent,
    coordinator_agent,
    fitness_advisor_agent,
    grammar_checker_agent,
    json_generator_agent,
    question_generation_agent,
    summarization_agent,
    translation_agent,
    trip_planner_agent,
    web_search_agent,
)


def create_swarm() -> Swarm:
    coordinator = coordinator_agent()
    return Swarm(
        nodes=[
            coordinator,
            summarization_agent(),
            translation_agent(),
            grammar_checker_agent(),
            fitness_advisor_agent(),
            code_explainer_agent(),
            coding_agent(),
            question_generation_agent(),
            json_generator_agent(),
            trip_planner_agent(),
            web_search_agent(),
            analysis_agent(),
        ],
        max_handoffs=6,
        max_iterations=8,
        execution_timeout=300.0,
        node_timeout=60.0,
        entry_point=coordinator,
    )
