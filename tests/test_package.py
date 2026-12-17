"""Packaging, license, and launcher compatibility checks."""

import asyncio
import tomllib
from pathlib import Path

import pytest

import server
from smhi_mcp import server as pkg

ROOT = Path(__file__).resolve().parents[1]


def test_root_launcher_reexports_public_api() -> None:
    assert server.get_weather_forecast is pkg.get_weather_forecast
    assert server.mcp is pkg.mcp
    assert server.main is pkg.main
    assert server.parse_forecast_data is pkg.parse_forecast_data


def test_project_script_and_repository_url() -> None:
    with (ROOT / "pyproject.toml").open("rb") as f:
        project = tomllib.load(f)["project"]
    assert project["name"] == "smhi-mcp"
    assert project["scripts"]["smhi-mcp"] == "smhi_mcp.server:main"
    assert project["urls"]["Repository"] == "https://github.com/Leopaexd/smhi-mcp"
    assert "smhi-weather-mcp" not in project["urls"]["Repository"]


def test_license_file_is_standard_mit() -> None:
    text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert "Permission is hereby granted" in text
    assert "SMHI" not in text
    assert "Creative Commons" not in text
    assert text.strip().splitlines()[-1] == "SOFTWARE."


def test_readme_carries_smhi_data_credit() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "Creative Commons Attribution 4.0 International (CC BY 4.0)" in readme
    assert "https://www.smhi.se/" in readme
    assert "https://creativecommons.org/licenses/by/4.0/" in readme


def test_main_http_transport_keeps_cloud_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: dict[str, object] = {}

    def fake_run(**kwargs: object) -> None:
        calls.update(kwargs)

    monkeypatch.setenv("MCP_TRANSPORT", "http")
    monkeypatch.setenv("PORT", "8765")
    monkeypatch.setattr(pkg.mcp, "run", fake_run)

    pkg.main()

    assert calls == {
        "transport": "http",
        "host": "0.0.0.0",
        "port": 8765,
        "show_banner": False,
    }


def test_main_defaults_to_stdio(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: dict[str, object] = {}

    def fake_run(**kwargs: object) -> None:
        calls.update(kwargs)

    monkeypatch.delenv("MCP_TRANSPORT", raising=False)
    monkeypatch.setattr(pkg.mcp, "run", fake_run)

    pkg.main()

    assert calls["transport"] == "stdio"
    assert calls["show_banner"] is False


def test_registered_tool_name() -> None:
    tools = asyncio.run(pkg.mcp.list_tools())
    assert [tool.name for tool in tools] == ["get_weather_forecast"]
