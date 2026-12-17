"""SMHI weather forecast MCP server."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("smhi-mcp")
except PackageNotFoundError:
    __version__ = "1.2.0"

__all__ = ["__version__"]
