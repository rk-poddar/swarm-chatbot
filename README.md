# Swarm Chatbot

A multi-agent assistant built with the Strands Agents SDK, Amazon Bedrock,
Streamlit, and SerpApi. A Swarm coordinator routes requests to the appropriate
specialist and can hand work between agents.

## What this workspace provides

- Ten general-purpose specialists: summarization, Maithili translation,
  grammar checking, fitness guidance, code explanation, coding, question
  generation, JSON generation, trip planning, and web search.
- A financial analyst for interpreting supplied financial data.
- A Swarm coordinator that routes requests and supports multi-agent handoffs.
- A Streamlit chat UI with automatic routing or a preferred specialist.
- A command-line example and an importable `run_swarm(query)` function.

The agents use `us.amazon.nova-pro-v1:0` by default.

## Agent capabilities

| Agent | Purpose |
|---|---|
| Coordinator | Routes user requests to the best specialist |
| Summarization | Summarizes supplied text and writes executive-ready reports |
| Translation | Translates English into Maithili |
| Grammar checker | Corrects grammar, spelling, and punctuation |
| Fitness advisor | Gives general fitness and workout guidance |
| Code explainer | Explains supplied code and execution flow |
| Coding assistant | Writes, debugs, and improves code |
| Question generator | Creates quizzes, interview questions, and exercises |
| JSON generator | Converts requirements into valid JSON |
| Trip planner | Creates itineraries and budget guidance |
| Web search | Searches current information with SerpApi and returns sources |
| Financial analyst | Identifies financial trends, risks, and opportunities |

For financial requests, the coordinator can use web search when current
information is needed, route findings to the financial analyst, and send the
analysis to summarization for an executive-ready response.

## Prompt behavior

The agents use explicit role, task, and output instructions to keep responses
focused and reliable:

- Current facts such as weather, exchange rates, market prices, schedules, and
  availability are routed through web search instead of being answered from
  memory.
- Web-search responses include the date, location or market, exact unit, and
  source links when available.
- Conflicting sources are presented as conflicts instead of selecting one
  value without explanation.
- Missing or uncertain current facts are labeled as unverified rather than
  guessed.
- Summaries preserve supplied context and separate it from verified current
  facts.
- Specialist responses follow structured formats and do not expose internal
  reasoning or `<thinking>` tags.

## Architecture

1. `src/streamlit_app.py` or `src/main.py` receives the request and sends it
   to the Swarm.
2. `src/orchestrator/swarm.py` creates the Swarm, registers all specialist
   agents, and uses the coordinator as the entry point.
3. The coordinator identifies the required capability and hands the request to
   the appropriate specialist with a focused task.
4. Current-fact requests are routed to the web-search specialist. It calls
   `src/tools/search_google_ai_mode.py`, verifies the requested date, unit,
   location or market, and returns source links.
5. Multi-step requests can continue through specialists:
   - Financial analysis: web search → analyst → summarization
   - Current-fact summary: web search → summarization
   - Other requests: coordinator → the most suitable specialist
6. `src/utils/extract_response.py` reads the final agent result and removes
   `<thinking>` blocks before the interface displays it.
7. The Streamlit UI displays the response and collaboration path; the CLI
   prints the response and path.

```mermaid
flowchart TD
    U["User request"] --> I{"Interface"}
    I -->|"Web"| ST["Streamlit chat"]
    I -->|"Terminal"| CLI["CLI"]
    ST --> CO["Coordinator"]
    CLI --> CO

    CO -->|"Simple task"| SP["Specialist agent"]
    CO -->|"Current external facts"| WS["Web search"]
    CO -->|"Financial analysis"| AN["Financial analyst"]

    WS -->|"Verified facts + sources"| SUM["Summarization"]
    WS -->|"Financial findings"| AN
    AN -->|"Executive report requested"| SUM
    SP -->|"Optional further handoff"| CO
    SUM --> R["Final user-facing response"]
    SP --> R
    AN --> R
    WS --> R

    R --> EX["Extract response"]
    EX --> OUT["Display response + agent path"]
```

The Swarm allows up to six handoffs and eight iterations, with a five-minute
execution timeout and a one-minute timeout per agent. The specialists used
depend on the request and the coordinator's routing.

## Project structure

```text
AgentMesh/
├── src/
│   ├── agents/                 # Coordinator and specialist factories
│   ├── orchestrator/           # Swarm configuration
│   ├── tools/                  # Financial and SerpApi tools
│   ├── utils/                  # Response extraction and cleanup
│   ├── main.py                 # Command-line entry point
│   └── streamlit_app.py        # Chat UI
├── tests/
│   ├── agents/
│   ├── orchestrator/
│   ├── tools/
│   ├── utils/
│   ├── test_main.py
│   └── test_streamlit_app.py
├── .env.example
├── requirements.txt
├── requirements-ui.txt
└── pyrightconfig.json
```

## Prerequisites

- Python 3.10 or later
- AWS credentials configured for Boto3
- Permission to invoke the configured Bedrock model in the selected region
- A SerpApi key to use web search

If you authenticate with AWS CLI login, run `aws login` before launching the
application.

## Installation

From the project root:

```bash
python3.15 -m venv .venv
source .venv/bin/activate
python3.15 -m pip install -r requirements-ui.txt
```

Replace `python3.15` with the command for your compatible Python interpreter
if needed. `requirements-ui.txt` installs the core dependencies and Streamlit.

## Environment configuration

Copy the example file to `.env`:

```bash
cp .env.example .env
```

Configure the model, region, and SerpApi key:

```dotenv
BEDROCK_MODEL_ID=us.amazon.nova-pro-v1:0
AWS_DEFAULT_REGION=us-east-1
SERPAPI_KEY=your-serpapi-api-key
```

Model ID and region default to the values above. `SERPAPI_KEY` is only needed
when a request uses web search. `.env` is ignored by Git; do not commit secrets.

## Run the Streamlit chat

```bash
streamlit run src/streamlit_app.py
```

Choose **Automatic (Swarm)** or a preferred specialist, then enter a message.
Conversation messages are kept in Streamlit session state and are not saved to
a database.

## Run the command-line example

```bash
python src/main.py
```

To submit a custom query from the project root:

```bash
PYTHONPATH=src python -c "from main import run_swarm; run_swarm('Explain retrieval-augmented generation and include current sources.')"
```

## Tool status

SerpApi web search is implemented and requires `SERPAPI_KEY`. Financial
calculation tools remain placeholders; provide figures in the prompt and
verify any calculated results.

## Tests

Run the local tests without making Bedrock or SerpApi requests:

```bash
python3.15 -m pip install -r requirements-test.txt
python build/run_tests.py
```

The build test runner executes pytest, writes coverage data to `build/.coverage`,
and generates an HTML report at `build/coverage_html/index.html`.
