from pathlib import Path
import sys
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from agents.writer_agent import writer_agent
from tools.financial_tools import editor, formatter


def test_writer_agent_registers_writing_tools() -> None:
    with (
        patch.dict(
            "os.environ",
            {
                "BEDROCK_MODEL_ID": "custom.model",
                "AWS_DEFAULT_REGION": "eu-west-1",
            },
            clear=True,
        ),
        patch("agents.writer_agent.load_dotenv"),
        patch("agents.writer_agent.BedrockModel") as bedrock_model,
        patch("agents.writer_agent.Agent") as agent_factory,
    ):
        writer_agent()

    agent_factory.assert_called_once()
    options = agent_factory.call_args.kwargs
    assert options["name"] == "writer"
    bedrock_model.assert_called_once_with(
        model_id="custom.model",
        region_name="eu-west-1",
    )
    assert options["model"] is bedrock_model.return_value
    assert options["tools"] == [editor, formatter]
