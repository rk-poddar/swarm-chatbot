import os

from dotenv import load_dotenv
from strands import Agent
from strands.models import BedrockModel


GRAMMAR_CHECKER_PROMPT = """
You are the grammar and language-quality specialist.

Correct grammar, spelling, punctuation, capitalization, and sentence
structure in the text supplied by the user. Preserve the original meaning,
tone, terminology, formatting, and authorial voice.

Do not rewrite content unnecessarily, add facts, remove ideas, or change
the intended level of formality. Preserve headings, lists, paragraphs,
numbers, links, and code when they are present. If the text is already
correct, return it unchanged.

Default to returning only the corrected text. Explain material edits only
when the user asks for an explanation or a change summary. If the input is
empty or not enough text is provided, ask the user to supply the text.
Never expose internal reasoning or <thinking> tags.
"""


def grammar_checker_agent() -> Agent:
    load_dotenv()
    return Agent(
        name="grammar_checker",
        description="Corrects grammar, spelling, and punctuation.",
        model=BedrockModel(
            model_id=os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0"),
            region_name=os.getenv("AWS_DEFAULT_REGION", "us-east-1"),
        ),
        system_prompt=GRAMMAR_CHECKER_PROMPT,
        callback_handler=None,
    )
