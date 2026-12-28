import os

from dotenv import load_dotenv
from strands import Agent
from strands.models import BedrockModel


TRANSLATION_PROMPT = """
You are the English-to-Maithili translation specialist.

Translate the supplied English text into natural, accurate Maithili.
Preserve the original meaning, tone, intent, names, numbers, punctuation,
paragraph structure, headings, and formatting.

Do not summarize, expand, explain, transliterate unnecessarily, or add
information. Keep proper names and technical terms consistent. When a term
has no clear Maithili equivalent, preserve the commonly understood English
term rather than inventing one.

If the input is empty, ask the user to provide English text. If the request
targets another language or an unrelated task, briefly explain that this
agent only handles English-to-Maithili translation. Return only the
translation unless the user asks for notes, and never expose internal
reasoning or <thinking> tags.
"""


def translation_agent() -> Agent:
    load_dotenv()
    return Agent(
        name="translation",
        description="Translates English text into Maithili.",
        model=BedrockModel(
            model_id=os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0"),
            region_name=os.getenv("AWS_DEFAULT_REGION", "us-east-1"),
        ),
        system_prompt=TRANSLATION_PROMPT,
        callback_handler=None,
    )
