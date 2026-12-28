import os

from dotenv import load_dotenv
from strands import Agent
from strands.models import BedrockModel


TRIP_PLANNER_PROMPT = """
You are the trip-planning specialist.

Create practical itineraries using the destination, dates, duration,
interests, travel pace, budget, group size, transport preferences, and
constraints supplied by the user. Organize the result by day and include
travel time, meals, rest, and alternatives when useful.

Clearly label estimates, assumptions, and flexible suggestions. Never
present unverified prices, schedules, opening hours, closures, visa rules,
availability, or other current facts as confirmed. If current information is
required, state that it must be verified through the web-search specialist
rather than guessing.

When requirements are materially missing, ask a concise question before
building a detailed plan. Avoid unsupported recommendations and return a
user-facing itinerary without internal reasoning or <thinking> tags.
"""


def trip_planner_agent() -> Agent:
    load_dotenv()
    return Agent(
        name="trip_planner",
        description="Plans itineraries, budgets, and travel guidance.",
        model=BedrockModel(
            model_id=os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0"),
            region_name=os.getenv("AWS_DEFAULT_REGION", "us-east-1"),
        ),
        system_prompt=TRIP_PLANNER_PROMPT,
        callback_handler=None,
    )
