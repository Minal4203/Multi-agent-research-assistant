"""
FastAPI server exposing the multi‑agent research pipeline for web preview.

Endpoints:
- GET /           : simple landing page with link to /docs
- GET /health     : health check
- POST /run       : run pipeline with JSON payload {task, config?, turns?, exec?}
"""

from __future__ import annotations

from typing import Optional

import os
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from autogen_assistant.orchestrator.sequential import run_pipeline
from autogen_assistant.orchestrator.paper import plan_paper, write_paper


class RunRequest(BaseModel):
    task: str
    config: Optional[str] = None
    turns: int = 6
    exec: bool = False
    paper: bool = False
    paper_style: Optional[str] = None
    paper_venue: Optional[str] = None
    paper_words: Optional[int] = None

class PlanRequest(BaseModel):
    task: str
    final_report: str
    style: Optional[str] = None
    target_venue: Optional[str] = None
    words: Optional[int] = None
    config: Optional[str] = None

class WriteRequest(BaseModel):
    outline: str
    style: Optional[str] = None
    words: Optional[int] = None
    config: Optional[str] = None


app = FastAPI(title="AutoGen Multi‑Agent Research Assistant")
# Serve frontend
frontend_dir = os.path.join(os.path.dirname(__file__), "frontend")
if os.path.isdir(frontend_dir):
    app.mount("/static", StaticFiles(directory=frontend_dir), name="static")


@app.get("/", include_in_schema=False)
def index():
    if os.path.isdir(frontend_dir):
        return RedirectResponse(url="/static/index.html")
    return RedirectResponse(url="/docs")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/run")
def run(req: RunRequest):
    try:
        result = run_pipeline(
            task=req.task,
            llm_config_path=req.config,
            max_turns_per_stage=req.turns,
            enable_code_execution=req.exec,
        )
        if req.paper:
            plan = plan_paper(
                task=req.task,
                final_report=result.get("final_report", ""),
                style=req.paper_style,
                target_venue=req.paper_venue,
                words=req.paper_words,
                llm_config_path=req.config,
            )
            write = write_paper(
                outline=plan.get("outline", ""),
                style=req.paper_style,
                words=req.paper_words,
                llm_config_path=req.config,
            )
            result["paper_outline"] = plan.get("outline", "")
            result["paper_text"] = write.get("paper", "")
        # Provide a friendly warning if LLM config appears missing
        if not os.path.exists(req.config or os.path.join(os.getcwd(), "OAI_CONFIG_LIST")):
            if req.paper:
                result["warning"] = "LLM config missing; using deterministic pipeline and paper outline/text."
            else:
                result["warning"] = "LLM config missing; outputs may be empty. Create OAI_CONFIG_LIST."
        return result
    except RuntimeError as e:
        return {"error": str(e)}


@app.post("/paper/plan")
def plan(req: PlanRequest):
    try:
        result = plan_paper(
            task=req.task,
            final_report=req.final_report,
            style=req.style,
            target_venue=req.target_venue,
            words=req.words,
            llm_config_path=req.config,
        )
        if not os.path.exists(req.config or os.path.join(os.getcwd(), "OAI_CONFIG_LIST")):
            result["warning"] = "LLM config missing; using deterministic outline."
        return result
    except RuntimeError as e:
        return {"error": str(e)}


@app.post("/paper/write")
def write(req: WriteRequest):
    try:
        result = write_paper(
            outline=req.outline,
            style=req.style,
            words=req.words,
            llm_config_path=req.config,
        )
        if not os.path.exists(req.config or os.path.join(os.getcwd(), "OAI_CONFIG_LIST")):
            result["warning"] = "LLM config missing; using fallback composer."
        return result
    except RuntimeError as e:
        return {"error": str(e)}
