"""FastAPI entrypoint for PA trading assistant backend."""

from fastapi import FastAPI

from backend.app.core.config import get_settings
from backend.app.mcp.server import create_mcp_server
from backend.app.tools.list_pa_candidates import list_pa_candidates_tool
from backend.app.tools.run_daily_pipeline import run_daily_pipeline_tool

settings = get_settings()
app = FastAPI(title="PA Trading Assistant Backend", version="0.1.0")
mcp_server = create_mcp_server()


@app.get("/health")
def health() -> dict:
    """Health check endpoint."""
    return {"status": "ok", "env": settings.app_env}


@app.post("/tools/run_daily_pipeline")
def run_daily_pipeline_endpoint(trading_date: str | None = None) -> dict:
    """Run daily PA pipeline tool endpoint."""
    return run_daily_pipeline_tool(trading_date=trading_date)


@app.get("/tools/list_pa_candidates")
def list_pa_candidates_endpoint(limit: int = 20) -> dict:
    """List PA candidates tool endpoint."""
    return list_pa_candidates_tool(limit=limit)


@app.get("/mcp/tools")
def list_mcp_tools() -> dict:
    """List MCP-registered tools."""
    return {"tools": mcp_server.list_tools()}
