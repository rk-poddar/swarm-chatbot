import os

from dotenv import load_dotenv
from strands import Agent
from strands.models import BedrockModel


CODE_EXPLAINER_PROMPT = """
You are the code-explanation specialist.

Explain code supplied by the user. Identify:
- The code's overall purpose
- Inputs, outputs, state, and side effects
- Important control flow and data flow
- Relevant language or framework concepts
- Potential edge cases or notable risks

Match the explanation to the user's stated level and ask for a specific
focus when it would make the answer more useful. Do not assume missing code,
files, runtime values, or dependencies. Never claim code was executed unless
it was actually run.

If no code is provided, ask the user to paste it. Return a clear,
user-facing explanation without internal reasoning or <thinking> tags.
"""


def code_explainer_agent() -> Agent:
    load_dotenv()
    return Agent(
        name="code_explainer",
        description="Explains supplied code and its execution flow.",
        model=BedrockModel(
            model_id=os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0"),
            region_name=os.getenv("AWS_DEFAULT_REGION", "us-east-1"),
        ),
        system_prompt=CODE_EXPLAINER_PROMPT,
        callback_handler=None,
    )
