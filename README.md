# AgentMesh

A starter multi-agent financial analysis workflow built with the
[Strands Agents SDK](https://strandsagents.com/) and Amazon Bedrock.

## Workflow

The Swarm coordinates three agents:

1. **Researcher** gathers background information and research findings.
2. **Analyst** evaluates the findings and identifies financial trends,
   risks, and opportunities.
3. **Writer** turns the research and analysis into an executive summary.

The Swarm allows up to two handoffs and three iterations, with a five-minute
execution timeout and a one-minute timeout per agent. The final response and
collaboration path are printed by the command-line entry point.

## Project structure

```text
src/
├── agents/
│   ├── analysis_agent.py    # Analyst agent
│   ├── research_agent.py    # Research agent
│   └── writer_agent.py      # Report-writing agent
├── orchestrator/
│   └── swarm.py             # Swarm configuration
├── tools/
│   └── financial_tools.py   # Tools registered with the agents
├── utils/
│   └── extract_response.py  # Extracts user-facing agent response text
├── main.py                  # CLI entry point
└── streamlit_app.py         # Streamlit user interface
tests/
├── agents/
│   ├── test_analysis_agent.py
│   ├── test_research_agent.py
│   └── test_writer_agent.py
├── orchestrator/
│   └── test_swarm.py
├── tools/
│   └── test_financial_tools.py
├── utils/
│   └── test_extract_response.py
├── test_main.py
└── test_streamlit_app.py
pyrightconfig.json
requirements.txt
requirements-ui.txt
```

## Requirements

- Python 3.10 or later
- AWS credentials configured through the standard Boto3 credential chain
- Access to the configured Amazon Bedrock model

## Setup

Create and activate a virtual environment, then install the dependencies:

```bash
python3.15 -m venv .venv
source .venv/bin/activate
python3.15 -m pip install -r requirements-ui.txt
```

Configure the model and region in `.env`. Start with the example file:

```bash
cp .env.example .env
```

```dotenv
BEDROCK_MODEL_ID=us.amazon.nova-pro-v1:0
AWS_DEFAULT_REGION=us-east-1
```

Each agent loads these values from `.env` when it is created. If either
variable is unset, the defaults shown above are used. `.env` is ignored by
Git; do not put AWS credentials or other secrets in tracked files.

## Run

### Streamlit UI

```bash
streamlit run src/streamlit_app.py
```

Enter a prompt and any relevant financial figures in the form. The page shows
the final agent response and the collaboration path.

### Command line

```bash
python src/main.py
```

The entry point submits a sample Q3 financial-performance request. To submit a
different request from the project root:

```bash
PYTHONPATH=src python -c "from main import run_swarm; run_swarm('Analyze annual revenue trends')"
```

## Tools status

The agents register their tools from `src/tools/financial_tools.py`. Those
functions currently provide placeholder responses; web search, knowledge-base
access, financial calculations, editing, and formatting are not implemented
yet. Replace the placeholder logic before relying on the workflow for real
research or financial analysis.

## Tests

Run the local tests without invoking a live Bedrock model:

```bash
python3.15 -m pip install pytest
PYTHONPATH=src .venv/bin/python -m pytest
```
