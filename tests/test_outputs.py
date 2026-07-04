import json
from pathlib import Path

import pytest

REPORT = Path("/app/report.json")

# Known-good values for the fixed /app/access.log (6 request lines):
#   * 6 total requests
#   * 3 distinct client IPs: 192.168.0.1, 192.168.0.2, 10.0.0.5
#   * /index.html is requested 3 times (the most of any path)
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


@pytest.fixture(scope="module")
def report():
    assert REPORT.exists(), "no report.json found at /app/report.json"
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Success criterion 1: /app/report.json exists and contains valid JSON (a single object)."""
    assert REPORT.exists(), "no report.json found at /app/report.json"
    try:
        data = json.loads(REPORT.read_text())
    except json.JSONDecodeError as exc:
        pytest.fail(f"report.json is not valid JSON: {exc}")
    assert isinstance(data, dict), "report.json must contain a single JSON object"


def test_total_requests(report):
    """Success criterion 2: total_requests equals the number of non-empty request lines."""
    assert report.get("total_requests") == EXPECTED_TOTAL_REQUESTS


def test_unique_ips(report):
    """Success criterion 3: unique_ips equals the number of distinct client IP addresses."""
    assert report.get("unique_ips") == EXPECTED_UNIQUE_IPS


def test_top_path(report):
    """Success criterion 4: top_path equals the most frequently requested path."""
    assert report.get("top_path") == EXPECTED_TOP_PATH
