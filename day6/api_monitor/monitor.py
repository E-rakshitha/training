"""Core monitoring logic (Participant 1): config loading + request/response handling."""
import json
import logging
import time
from datetime import datetime

import requests

logger = logging.getLogger("api_monitor")

DEFAULT_SETTINGS = {
    "default_timeout": 5,          # seconds
    "default_expected_status": 200,
    "slow_threshold_ms": 1500,     # above this => SLOW
}


class ConfigError(Exception):
    """Raised when the configuration file is missing or invalid."""


def load_config(path="config.json"):
    """Read and validate the endpoint configuration file."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            config = json.load(f)
    except FileNotFoundError:
        raise ConfigError(f"Config file not found: {path}")
    except json.JSONDecodeError as e:
        raise ConfigError(f"Invalid JSON in {path}: {e}")

    validate_config(config)
    settings = {**DEFAULT_SETTINGS, **config.get("settings", {})}
    config["settings"] = settings
    logger.info("Loaded %d endpoints from %s", len(config["endpoints"]), path)
    return config


def validate_config(config):
    if not isinstance(config, dict) or not isinstance(config.get("endpoints"), list):
        raise ConfigError("Config must contain an 'endpoints' list")
    if not config["endpoints"]:
        raise ConfigError("'endpoints' list is empty")
    for i, ep in enumerate(config["endpoints"]):
        if not ep.get("name") or not ep.get("url"):
            raise ConfigError(f"Endpoint #{i + 1} needs both 'name' and 'url'")
        if not str(ep["url"]).startswith(("http://", "https://")):
            raise ConfigError(f"Endpoint '{ep['name']}' URL must start with http:// or https://")


def check_endpoint(endpoint, settings=None, session=None):
    """Send one request and return a result dictionary.

    Status values: UP, SLOW, DOWN (wrong status code), TIMEOUT, ERROR.
    """
    settings = {**DEFAULT_SETTINGS, **(settings or {})}
    timeout = endpoint.get("timeout", settings["default_timeout"])
    expected = endpoint.get("expected_status", settings["default_expected_status"])
    http = session or requests

    result = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "name": endpoint["name"],
        "url": endpoint["url"],
        "expected_status": expected,
        "status_code": None,
        "response_time_ms": None,
        "status": "ERROR",
        "error": "",
    }

    start = time.perf_counter()
    try:
        resp = http.get(endpoint["url"], timeout=timeout)
        elapsed_ms = round((time.perf_counter() - start) * 1000, 2)
        result["status_code"] = resp.status_code
        result["response_time_ms"] = elapsed_ms

        if resp.status_code != expected:
            result["status"] = "DOWN"
            result["error"] = f"Expected {expected}, got {resp.status_code}"
        elif elapsed_ms > settings["slow_threshold_ms"]:
            result["status"] = "SLOW"
            result["error"] = f"Response slower than {settings['slow_threshold_ms']} ms"
        else:
            result["status"] = "UP"
    except requests.exceptions.Timeout:
        result["status"] = "TIMEOUT"
        result["error"] = f"No response within {timeout}s"
    except requests.exceptions.ConnectionError as e:
        result["error"] = f"Connection error: {type(e).__name__}"
    except requests.exceptions.RequestException as e:
        result["error"] = f"Request failed: {e}"
    except Exception as e:  # last-resort safety net so one bad endpoint never stops the run
        result["error"] = f"Unexpected error: {e}"

    level = logging.INFO if result["status"] == "UP" else logging.WARNING
    logger.log(level, "%s | %s | code=%s | %s ms | %s",
               result["name"], result["status"], result["status_code"],
               result["response_time_ms"], result["error"])
    return result


def run_checks(config):
    """Check every endpoint in the config and return a list of results."""
    results = []
    with requests.Session() as session:
        for ep in config["endpoints"]:
            results.append(check_endpoint(ep, config["settings"], session))
    return results
