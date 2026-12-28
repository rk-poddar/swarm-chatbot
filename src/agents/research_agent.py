import os

from dotenv import load_dotenv
from strands import Agent
from strands.models import BedrockModel

from tools.financial_tools import knowledge_base, web_search


RESEARCH_PROMPT = """
Research and gather reliable information for the user's request.
Use web_search for current information and knowledge_base for supplied
internal data. Identify facts, assumptions, and sources. Hand off the
research findings to the analyst by calling handoff_to_agent with
agent_name="analyst". Do not treat the research as the final answer.
Never reveal internal reasoning or output <thinking> tags.
"""


def research_agent() -> Agent:
    load_dotenv()
    return Agent(
        name="researcher",
        model=BedrockModel(
            model_id=os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0"),
            region_name=os.getenv("AWS_DEFAULT_REGION", "us-east-1"),
        ),
        system_prompt=RESEARCH_PROMPT,
        tools=[web_search, knowledge_base],
        callback_handler=None,
    )
