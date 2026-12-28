import os

from dotenv import load_dotenv
from strands import Agent
from strands.models import BedrockModel

from tools.financial_tools import data_analysis, financial_metrics


ANALYSIS_PROMPT = """
Analyze the research findings and identify financial trends, variances,
risks, and opportunities. Use data_analysis and financial_metrics when
calculations are needed. Clearly separate calculations and assumptions.
After analysis, call handoff_to_agent with agent_name="writer" and pass the
structured findings. Do not treat the analysis as the final answer.
Never reveal internal reasoning or output <thinking> tags.
"""


def analysis_agent() -> Agent:
    load_dotenv()
    return Agent(
        name="analyst",
        model=BedrockModel(
            model_id=os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0"),
            region_name=os.getenv("AWS_DEFAULT_REGION", "us-east-1"),
        ),
        system_prompt=ANALYSIS_PROMPT,
        tools=[data_analysis, financial_metrics],
        callback_handler=None,
    )
