import os

from dotenv import load_dotenv
from strands import Agent
from strands.models import BedrockModel

from tools.financial_tools import editor, formatter


WRITER_PROMPT = """
Create an executive-ready final report from the research and analysis.
Use editor and formatter where helpful. Preserve important facts and
assumptions, avoid unsupported claims, and return a concise, actionable
summary in Markdown.
Return only the user-facing report. Never reveal internal reasoning or output
<thinking> tags.
"""


def writer_agent() -> Agent:
    load_dotenv()
    return Agent(
        name="writer",
        model=BedrockModel(
            model_id=os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0"),
            region_name=os.getenv("AWS_DEFAULT_REGION", "us-east-1"),
        ),
        system_prompt=WRITER_PROMPT,
        tools=[editor, formatter],
        callback_handler=None,
    )
