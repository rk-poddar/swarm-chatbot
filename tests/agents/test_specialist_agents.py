from importlib import import_module
from pathlib import Path
import sys
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))


SPECIALISTS = [
    ("summarization_agent", "summarization_agent", "summarization"),
    ("translation_agent", "translation_agent", "translation"),
    ("grammar_checker_agent", "grammar_checker_agent", "grammar_checker"),
    ("fitness_advisor_agent", "fitness_advisor_agent", "fitness_advisor"),
    ("code_explainer_agent", "code_explainer_agent", "code_explainer"),
    ("coding_agent", "coding_agent", "coding"),
    ("question_generation_agent", "question_generation_agent", "question_generation"),
    ("json_generator_agent", "json_generator_agent", "json_generator"),
    ("trip_planner_agent", "trip_planner_agent", "trip_planner"),
    ("web_search_agent", "web_search_agent", "web_search"),
    ("coordinator_agent", "coordinator_agent", "coordinator"),
]

PROMPT_CONSTANTS = [
    ("analysis_agent", "ANALYSIS_PROMPT"),
    ("code_explainer_agent", "CODE_EXPLAINER_PROMPT"),
    ("coding_agent", "CODING_PROMPT"),
    ("coordinator_agent", "COORDINATOR_PROMPT"),
    ("fitness_advisor_agent", "FITNESS_ADVISOR_PROMPT"),
    ("grammar_checker_agent", "GRAMMAR_CHECKER_PROMPT"),
    ("json_generator_agent", "JSON_GENERATOR_PROMPT"),
    ("question_generation_agent", "QUESTION_GENERATION_PROMPT"),
    ("summarization_agent", "SUMMARIZATION_PROMPT"),
    ("translation_agent", "TRANSLATION_PROMPT"),
    ("trip_planner_agent", "TRIP_PLANNER_PROMPT"),
    ("web_search_agent", "WEB_SEARCH_PROMPT"),
]


@pytest.mark.parametrize(("module_name", "factory_name", "agent_name"), SPECIALISTS)
def test_specialist_factory_configures_bedrock_agent(
    module_name: str,
    factory_name: str,
    agent_name: str,
) -> None:
    module = import_module(f"agents.{module_name}")

    with (
        patch.dict(
            "os.environ",
            {
                "BEDROCK_MODEL_ID": "custom.model",
                "AWS_DEFAULT_REGION": "eu-west-1",
            },
            clear=True,
        ),
        patch.object(module, "load_dotenv"),
        patch.object(module, "BedrockModel") as bedrock_model,
        patch.object(module, "Agent") as agent_factory,
    ):
        getattr(module, factory_name)()

    bedrock_model.assert_called_once_with(
        model_id="custom.model",
        region_name="eu-west-1",
    )
    assert agent_factory.call_args.kwargs["name"] == agent_name
    assert agent_factory.call_args.kwargs["model"] is bedrock_model.return_value


def test_current_fact_prompts_require_search_and_verified_output() -> None:
    coordinator = import_module("agents.coordinator_agent")
    web_search = import_module("agents.web_search_agent")
    summarization = import_module("agents.summarization_agent")

    assert "Always route to web_search before answering" in (
        coordinator.COORDINATOR_PROMPT
    )
    assert "Do not invent or silently reuse a price" in (
        coordinator.COORDINATOR_PROMPT
    )
    assert "Include the date" in (
        web_search.WEB_SEARCH_PROMPT
    )
    assert "Do not infer" in web_search.WEB_SEARCH_PROMPT
    assert "could not" in summarization.SUMMARIZATION_PROMPT
    assert "be verified" in summarization.SUMMARIZATION_PROMPT


@pytest.mark.parametrize(("module_name", "prompt_name"), PROMPT_CONSTANTS)
def test_agent_prompt_defines_role_and_output_guardrails(
    module_name: str,
    prompt_name: str,
) -> None:
    module = import_module(f"agents.{module_name}")
    prompt = getattr(module, prompt_name)
    normalized_prompt = " ".join(prompt.split())

    assert prompt.strip()
    assert "You are" in prompt
    assert "internal reasoning" in normalized_prompt
    assert "<thinking>" in prompt
