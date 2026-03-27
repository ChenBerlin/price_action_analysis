"""Minimal MCP-style server facade for exposing local tools to OpenClaw."""

from collections.abc import Callable
from typing import Any

from backend.app.tools.list_pa_candidates import list_pa_candidates_tool
from backend.app.tools.run_daily_pipeline import run_daily_pipeline_tool


class MCPToolServer:
    """Simple in-process tool registry that mimics MCP tool dispatch."""

    def __init__(self) -> None:
        """Initialize tool registry with built-in PA tools."""
        self._tools: dict[str, Callable[..., dict[str, Any]]] = {
            "run_daily_pipeline": run_daily_pipeline_tool,
            "list_pa_candidates": list_pa_candidates_tool,
        }

    def list_tools(self) -> list[str]:
        """Return all registered tool names."""
        return sorted(self._tools.keys())

    def call_tool(self, tool_name: str, **kwargs: Any) -> dict[str, Any]:
        """Call a registered tool by name and pass keyword arguments."""
        if tool_name not in self._tools:
            return {
                "status": "error",
                "message": f"Tool '{tool_name}' is not registered.",
            }
        return self._tools[tool_name](**kwargs)


def create_mcp_server() -> MCPToolServer:
    """Create and return the MCP server instance."""
    return MCPToolServer()
