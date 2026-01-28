# Multi‑Agent Research Assistant (AutoGen/AG2)

This project demonstrates a beginner‑friendly, modular multi‑agent research assistant built with AutoGen (AG2). It defines four roles and orchestrates them sequentially:

- User: human proxy that starts the task and optionally executes code
- Researcher: plans and gathers information using the LLM (optionally tools)
- Analyzer: critiques, validates, and synthesizes findings
- Writer: composes the final deliverable in structured form
  # input-output:
  input(user-query):
  Compare popular LLM agent frameworks and recommend the most suitable one for a small development team.
system output(condensed):
  The system performed a multi-stage research workflow:
  1. Research:
   - Identified major LLM agent frameworks including AutoGen (AG2), LangChain,
     LangGraph, and CrewAI.
 2. Analysis:
   - Compared frameworks based on orchestration capability, ease of use,
     scalability, and learning curve.
 3. Key Findings:
   - AutoGen (AG2): Strong multi-agent orchestration and human-in-the-loop support,
     suitable for research-heavy workflows.
   - LangChain: Large ecosystem and integrations, but can become complex.
   - LangGraph: Robust stateful workflows, higher design complexity.
   - CrewAI: Simple role-based agents, ideal for small teams.
 4. Recommendation:
   - CrewAI for quick adoption and small teams.
   - AutoGen (AG2) for advanced multi-agent research systems.

 5. Additional Output:
   - Generated a structured research summary.
   - Produced a research paper outline including abstract, methodology, and results sections.


## Prerequisites

- Python 3.10–3.13
- Install AG2 (AutoGen alias):

```bash
pip install "ag2[openai]"
```

- Create an LLM config file named `OAI_CONFIG_LIST` in the project root:

```json
[
  { "model": "gpt-5", "api_key": "YOUR_OPENAI_API_KEY" }
]
```

## Quick Start

```bash
python -m autogen_assistant.main --task "Compare LLM agent frameworks and recommend one."
```

The script will:
- Run the User ↔ Researcher conversation to produce a research summary
- Pass the research to the Analyzer for critique and synthesis
- Ask the Writer to produce a clean final report

## Web Preview

Start a local web server and open the interactive docs:

```bash
pip install "ag2[openai]" fastapi uvicorn
python -m uvicorn autogen_assistant.server:app --host 127.0.0.1 --port 8000
```

- Visit http://127.0.0.1:8000/ for a simple landing page
- Visit http://127.0.0.1:8000/docs to try the POST /run endpoint

## Project Layout

```
autogen_assistant/
  agents/
    user.py          # UserProxyAgent wrapper
    researcher.py    # Researcher agent (ConversableAgent)
    analyzer.py      # Analyzer agent (ConversableAgent)
    writer.py        # Writer agent (ConversableAgent)
  orchestrator/
    sequential.py    # Orchestrates the 4 agents in stages
  config.py          # Loads LLM configuration (OAI_CONFIG_LIST)
  main.py            # CLI entry point
  server.py          # FastAPI web server exposing /run
```

## Notes

- No secrets are stored in code; API keys are loaded from `OAI_CONFIG_LIST`
- If you don’t have an API key, you can still run but agents won’t produce LLM outputs
- To enable code execution by the User agent, see comments in `user.py`

## Deploy

### Docker (recommended)

Create `OAI_CONFIG_LIST` locally and keep it out of source control. Then:

```bash
docker build -t autogen-assistant .
docker run -p 8000:8000 -v %cd%/OAI_CONFIG_LIST:/app/OAI_CONFIG_LIST autogen-assistant
```

Open http://localhost:8000/docs and invoke POST /run with your task.

### Manual (Windows)

```bash
pip install "ag2[openai]" fastapi uvicorn
python -m uvicorn autogen_assistant.server:app --host 0.0.0.0 --port 8000
```

Place `OAI_CONFIG_LIST` in the working directory. Avoid committing secrets.

