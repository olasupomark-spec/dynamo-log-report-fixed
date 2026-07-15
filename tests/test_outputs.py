import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "Expected the JSON report artifact at /app/report.json"
    try:
        return json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError(f"/app/report.json is not valid JSON: {exc}") from exc


def test_success_criterion_1_report_has_exact_json_schema():
    """Success criterion 1: /app/report.json is valid JSON with exactly the required top-level keys."""
    report = load_report()
    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report) == {
        "total_requests",
        "unique_client_ips",
        "requests_by_path",
        "most_requested_path",
    }


def test_success_criterion_2_total_requests_counts_non_empty_lines():
    """Success criterion 2: total_requests equals the number of non-empty log lines."""
    report = load_report()
    assert report["total_requests"] == 6


def test_success_criterion_3_unique_client_ips_are_sorted_and_distinct():
    """Success criterion 3: unique_client_ips contains each client IP exactly once in lexicographic order."""
    report = load_report()
    assert report["unique_client_ips"] == ["10.0.0.5", "192.168.0.1", "192.168.0.2"]


def test_success_criterion_4_requests_by_path_counts_all_repeats():
    """Success criterion 4: requests_by_path counts every requested path, including repeated requests."""
    report = load_report()
    assert report["requests_by_path"] == {
        "/about.html": 2,
        "/api/login": 1,
        "/index.html": 3,
    }


def test_success_criterion_5_most_requested_path_uses_count_then_lexicographic_tie_break():
    """Success criterion 5: most_requested_path is highest-count path, with lexicographic tie-break if needed."""
    report = load_report()
    assert report["most_requested_path"] == "/index.html"
