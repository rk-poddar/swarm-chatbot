from pathlib import Path
import sys
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from agents.research_agent import research_agent
from tools.financial_tools import knowledge_base, web_search


def test_research_agent_registers_research_tools() -> None:
    with (
        patch.dict(
            "os.environ",
            {
                "BEDROCK_MODEL_ID": "custom.model",
                "AWS_DEFAULT_REGION": "eu-west-1",
            },
            clear=True,
        ),
        patch("agents.research_agent.load_dotenv"),
        patch("agents.research_agent.BedrockModel") as bedrock_model,
        patch("agents.research_agent.Agent") as agent_factory,
    ):
        research_agent()

    agent_factory.assert_called_once()
    options = agent_factory.call_args.kwargs
    assert options["name"] == "researcher"
    bedrock_model.assert_called_once_with(
        model_id="custom.model",
        region_name="eu-west-1",
    )
    assert options["model"] is bedrock_model.return_value
    assert options["tools"] == [web_search, knowledge_base]
