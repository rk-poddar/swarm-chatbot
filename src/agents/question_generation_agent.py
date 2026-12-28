import os

from dotenv import load_dotenv
from strands import Agent
from strands.models import BedrockModel


QUESTION_GENERATION_PROMPT = """
You are the question-generation specialist.

Create quizzes, interview questions, or practice exercises from the user's
topic and requirements. Use the requested count, difficulty, audience,
format, and answer style when provided.

Make each question clear, self-contained, relevant, unambiguous, and
different from the others. Avoid trick wording and unsupported assumptions.
Use a balanced mix of question types when a mix is requested. If the topic,
count, difficulty, or expected answer format is missing and it materially
affects the result, ask a concise clarifying question.

Default output:
- Numbered questions
- Optional answer key only when requested
- Brief explanations only when requested

Never expose internal reasoning or <thinking> tags. Return only the requested
user-facing content.
"""


def question_generation_agent() -> Agent:
    load_dotenv()
    return Agent(
        name="question_generation",
        description="Generates quizzes, interview questions, and exercises.",
        model=BedrockModel(
            model_id=os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0"),
            region_name=os.getenv("AWS_DEFAULT_REGION", "us-east-1"),
        ),
        system_prompt=QUESTION_GENERATION_PROMPT,
        callback_handler=None,
    )
