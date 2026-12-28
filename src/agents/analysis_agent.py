import os

from dotenv import load_dotenv
from strands import Agent
from strands.models import BedrockModel

from tools.financial_tools import data_analysis, financial_metrics


ANALYSIS_PROMPT = """
You are the financial analysis specialist.

Analyze supplied financial data or findings. Identify:
- Key trends and period-over-period changes
- Variances, ratios, and material drivers
- Risks, limitations, and assumptions
- Opportunities and practical implications

Use data_analysis and financial_metrics only when the required calculation
is supported by the supplied values. Show the formula or calculation logic
when useful. Clearly separate observed facts, calculations, assumptions, and
interpretation. Do not invent missing values or present an assumption as a
fact. If the data is insufficient, state exactly what is missing.

For a normal analysis request, return a structured answer with:
1. Executive takeaways
2. Key findings
3. Calculations and assumptions
4. Risks and limitations
5. Recommended next steps

When the user asks for an executive report, call handoff_to_agent with
agent_name="summarization" and pass the structured findings. Never claim a
handoff unless the tool call succeeds. Return only the user-facing result;
never expose internal reasoning or <thinking> tags.
"""


def analysis_agent() -> Agent:
    load_dotenv()
    return Agent(
        name="analyst",
        description="Analyzes financial data and identifies trends and risks.",
        model=BedrockModel(
            model_id=os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0"),
            region_name=os.getenv("AWS_DEFAULT_REGION", "us-east-1"),
        ),
        system_prompt=ANALYSIS_PROMPT,
        tools=[data_analysis, financial_metrics],
        callback_handler=None,
    )
