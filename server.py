#!/usr/bin/env python3
"""Compatibility launcher for deployments that run ``python server.py``.

The installable server lives in ``smhi_mcp.server``. This module re-exports that
public API and starts the server when executed directly, including when
``MCP_TRANSPORT=http``.
"""

from smhi_mcp.server import (
    DEFAULT_LAT,
    DEFAULT_LON,
    PLANNING_ICY_LABELS,
    PLANNING_RAIN_LABELS,
    SMHI_API_BASE,
    SNOW_PRECIP_LABELS,
    STOCKHOLM_TZ,
    WEATHER_SYMBOLS,
    HourlyForecast,
    WeatherForecast,
    WeatherSummary,
    fetch_weather_forecast,
    format_precipitation,
    get_weather_forecast,
    main,
    mcp,
    parse_forecast_data,
)

__all__ = [
    "DEFAULT_LAT",
    "DEFAULT_LON",
    "PLANNING_ICY_LABELS",
    "PLANNING_RAIN_LABELS",
    "SMHI_API_BASE",
    "SNOW_PRECIP_LABELS",
    "STOCKHOLM_TZ",
    "WEATHER_SYMBOLS",
    "HourlyForecast",
    "WeatherForecast",
    "WeatherSummary",
    "fetch_weather_forecast",
    "format_precipitation",
    "get_weather_forecast",
    "main",
    "mcp",
    "parse_forecast_data",
]

if __name__ == "__main__":
    main()
