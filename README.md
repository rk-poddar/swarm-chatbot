# AgentMesh

A Python multi-agent financial analysis starter built with the
[Strands Agents SDK](https://strandsagents.com/), Amazon Bedrock, and
Streamlit. It provides a small web UI and a command-line entry point backed
by a three-agent Swarm.

## What this workspace provides

- A Swarm that coordinates a researcher, financial analyst, and report writer.
- A Streamlit form for entering a request and viewing the response and agent
  collaboration path.
- A command-line example and an importable `run_swarm(query)` function.
- Bedrock model ID and AWS region configuration through `.env`.
- A focused test suite that does not invoke a live Bedrock model.

The agents use the `us.amazon.nova-pro-v1:0` Amazon Bedrock model by default.

## Agent capabilities

| Agent     | Purpose |
|-----------|---------|
| Researcher | Gather background information and research findings for the request |
| Analyst | Identify financial trends, risks, and opportunities from supplied findings |
| Writer | Turn research and analysis into an executive summary |

The Swarm starts with the researcher. Agents can hand off to other agents using
the Swarm coordination tool. The actual collaboration path depends on the
agents' decisions for each request.

## Architecture

The runtime flow is:

1. `src/streamlit_app.py` or `src/main.py` receives a user query.
2. `src/orchestrator/swarm.py` creates the Swarm and configures its agents,
   handoff limit, iteration limit, and timeouts.
3. `src/agents/` creates the researcher, analyst, and writer using the
   configured Bedrock model.
4. The agents can hand off the request and findings through the Swarm.
5. `src/utils/extract_response.py` extracts user-facing text and removes
   `<thinking>` blocks before the response is displayed.
6. The Streamlit UI or CLI displays the response and collaboration path.

```mermaid
flowchart TD
    U["User request"] --> I{"Interface"}
    I -->|"Web"| S["Streamlit UI"]
    I -->|"Terminal"| C["CLI"]
    S --> W["Strands Swarm"]
    C --> W
    W --> R["Researcher"]
    R -->|"Handoff when needed"| A["Analyst"]
    A -->|"Handoff when needed"| X["Writer"]
    R --> O["Display response"]
    A --> O
    X --> O
```

The Swarm allows up to two handoffs and three iterations, with a five-minute
execution timeout and a one-minute timeout per agent.

## Project structure

```text
AgentMesh/
├── src/
│   ├── agents/                 # Research, analysis, and writer agents
│   ├── orchestrator/           # Strands Swarm configuration
│   ├── tools/                  # Tools registered with the agents
│   ├── utils/                  # Response extraction and cleanup
│   ├── main.py                 # Command-line entry point
│   └── streamlit_app.py        # Streamlit interface
├── tests/
│   ├── agents/                 # Agent configuration tests
│   ├── orchestrator/           # Swarm configuration tests
│   ├── tools/                  # Tool tests
│   ├── utils/                  # Response extraction tests
│   ├── test_main.py
│   └── test_streamlit_app.py
├── .env.example                # Example model and region settings
├── requirements.txt            # Core dependencies
├── requirements-ui.txt         # Core dependencies plus Streamlit
└── pyrightconfig.json
```

## Prerequisites

- Python 3.10 or later
- AWS credentials configured for Boto3
- Permission to invoke the configured Amazon Bedrock model in the selected
  region

Boto3 uses the standard AWS credential provider chain. If using AWS CLI login,
authenticate with `aws login` before running the app.

## Installation

From the workspace root, create a virtual environment using a compatible
Python interpreter and install the UI requirements:

```bash
python3.15 -m venv .venv
source .venv/bin/activate
python3.15 -m pip install -r requirements-ui.txt
```

`requirements-ui.txt` includes the core requirements and Streamlit. If your
compatible interpreter uses a different command, replace `python3.15` with
that command.

## Environment configuration

Copy the example file to `.env` in the workspace root:

```bash
cp .env.example .env
```

Set the Bedrock model ID and region:

```dotenv
BEDROCK_MODEL_ID=us.amazon.nova-pro-v1:0
AWS_DEFAULT_REGION=us-east-1
```

Both settings are optional; the values above are used by default. `.env` is
ignored by Git. Do not commit credentials, access keys, or other secrets.

## Run the Streamlit UI

```bash
streamlit run src/streamlit_app.py
```

Enter a request and any financial figures to analyze. The page displays the
latest agent response and the collaboration path. The current UI does not
persist conversations between sessions.

## Run the command-line example

```bash
python src/main.py
```

The script submits a sample Q2/Q3 comparison. To submit a custom query from the
project root:

```bash
PYTHONPATH=src python -c "from main import run_swarm; run_swarm('Compare these financial results: ...')"
```

## Tools status

The agents register the tools in `src/tools/financial_tools.py`. They are
currently placeholders: web search and knowledge-base lookup are not
connected, financial analysis tools do not calculate metrics, and the writer
tools currently pass text through. Supply the data in your prompt and treat
responses as a starter workflow until these tools are implemented.

## Tests

Install pytest if it is not already available, then run the suite:

```bash
python3.15 -m pip install pytest
PYTHONPATH=src .venv/bin/python -m pytest
```

The tests cover agent configuration, Swarm setup, tool placeholders, response
cleanup, CLI behavior, and Streamlit startup. They do not make Bedrock requests.
