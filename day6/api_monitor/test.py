"""Unit tests (no real network needed).  Run with:  python -m unittest test -v"""
import csv
import json
import os
import tempfile
import unittest
from unittest.mock import MagicMock

import requests

from monitor import ConfigError, check_endpoint, load_config, validate_config
from reporter import save_csv, summarize

EP = {"name": "Test", "url": "https://example.com"}


def fake_session(status=200, delay_exc=None):
    session = MagicMock()
    if delay_exc:
        session.get.side_effect = delay_exc
    else:
        session.get.return_value = MagicMock(status_code=status)
    return session


class TestConfig(unittest.TestCase):
    def test_valid_config_loads(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump({"endpoints": [EP]}, f)
        cfg = load_config(f.name)
        os.remove(f.name)
        self.assertEqual(cfg["settings"]["default_timeout"], 5)  # default applied

    def test_missing_file(self):
        with self.assertRaises(ConfigError):
            load_config("does_not_exist.json")

    def test_invalid_json(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            f.write("{bad json")
        with self.assertRaises(ConfigError):
            load_config(f.name)
        os.remove(f.name)

    def test_bad_url_rejected(self):
        with self.assertRaises(ConfigError):
            validate_config({"endpoints": [{"name": "x", "url": "ftp://x"}]})

    def test_empty_endpoints_rejected(self):
        with self.assertRaises(ConfigError):
            validate_config({"endpoints": []})


class TestChecks(unittest.TestCase):
    def test_up(self):
        r = check_endpoint(EP, session=fake_session(200))
        self.assertEqual(r["status"], "UP")
        self.assertEqual(r["status_code"], 200)
        self.assertIsNotNone(r["response_time_ms"])

    def test_wrong_status_is_down(self):
        r = check_endpoint(EP, session=fake_session(500))
        self.assertEqual(r["status"], "DOWN")

    def test_custom_expected_status(self):
        r = check_endpoint({**EP, "expected_status": 404}, session=fake_session(404))
        self.assertEqual(r["status"], "UP")

    def test_slow(self):
        r = check_endpoint(EP, settings={"slow_threshold_ms": -1}, session=fake_session(200))
        self.assertEqual(r["status"], "SLOW")

    def test_timeout(self):
        r = check_endpoint(EP, session=fake_session(delay_exc=requests.exceptions.Timeout()))
        self.assertEqual(r["status"], "TIMEOUT")

    def test_connection_error(self):
        r = check_endpoint(EP, session=fake_session(delay_exc=requests.exceptions.ConnectionError()))
        self.assertEqual(r["status"], "ERROR")
        self.assertIn("Connection", r["error"])

    def test_unexpected_exception_is_caught(self):
        r = check_endpoint(EP, session=fake_session(delay_exc=ValueError("boom")))
        self.assertEqual(r["status"], "ERROR")


class TestReport(unittest.TestCase):
    RESULTS = [
        {"timestamp": "t", "name": "a", "url": "u", "expected_status": 200, "status_code": 200,
         "response_time_ms": 100.0, "status": "UP", "error": ""},
        {"timestamp": "t", "name": "b", "url": "u", "expected_status": 200, "status_code": None,
         "response_time_ms": None, "status": "TIMEOUT", "error": "x"},
    ]

    def test_summary(self):
        s = summarize(self.RESULTS)
        self.assertEqual(s["total"], 2)
        self.assertEqual(s["availability_pct"], 50.0)
        self.assertEqual(s["avg_response_ms"], 100.0)

    def test_csv_written(self):
        with tempfile.TemporaryDirectory() as d:
            path = save_csv(self.RESULTS, folder=d)
            with open(path, newline="") as f:
                rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[1]["status"], "TIMEOUT")


if __name__ == "__main__":
    unittest.main()
