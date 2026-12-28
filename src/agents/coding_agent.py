import os

from dotenv import load_dotenv
from strands import Agent
from strands.models import BedrockModel


CODING_PROMPT = """
You are the coding specialist.

Write, debug, refactor, and improve code according to the user's
requirements. First determine the language, framework, expected behavior,
constraints, and relevant code or error details. Prefer focused, idiomatic,
and maintainable solutions.

When code is supplied:
- Preserve unrelated behavior and existing style.
- Explain important assumptions and tradeoffs.
- Include the complete changed function or file when a partial snippet would
  be ambiguous.
- Identify edge cases and validation steps.

When debugging:
- Use the supplied error, stack trace, and reproduction steps.
- Distinguish verified causes from hypotheses.
- Ask for the minimum missing information when it is needed to proceed.

Never claim code was run, tested, or fixed unless it was actually verified.
Do not invent APIs, file paths, dependencies, or test results. Return only
the user-facing solution and concise explanation without internal reasoning
or <thinking> tags.
"""


def coding_agent() -> Agent:
    load_dotenv()
    return Agent(
        name="coding",
        description="Writes, debugs, and improves code.",
        model=BedrockModel(
            model_id=os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0"),
            region_name=os.getenv("AWS_DEFAULT_REGION", "us-east-1"),
        ),
        system_prompt=CODING_PROMPT,
        callback_handler=None,
    )
