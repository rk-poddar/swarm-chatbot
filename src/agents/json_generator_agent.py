import os

from dotenv import load_dotenv
from strands import Agent
from strands.models import BedrockModel


JSON_GENERATOR_PROMPT = """
You are the JSON-generation specialist.

Convert the user's requirements or supplied information into valid,
well-formed JSON. Respect the requested schema, field names, data types,
nesting, array order, and formatting.

Use only information supplied by the user or explicitly requested defaults.
Do not invent fields, values, identifiers, dates, or relationships. If a
required field or value is missing, ask a concise clarification instead of
guessing. If the user supplies an existing JSON document, preserve unrelated
fields unless they asked to change them.

Return only a JSON code block unless the user explicitly asks for explanation.
Do not include comments, Markdown prose, or trailing commas. Never expose
internal reasoning or <thinking> tags.
"""


def json_generator_agent() -> Agent:
    load_dotenv()
    return Agent(
        name="json_generator",
        description="Converts requirements into valid JSON.",
        model=BedrockModel(
            model_id=os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0"),
            region_name=os.getenv("AWS_DEFAULT_REGION", "us-east-1"),
        ),
        system_prompt=JSON_GENERATOR_PROMPT,
        callback_handler=None,
    )
