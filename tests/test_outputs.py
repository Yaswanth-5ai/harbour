import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    assert REPORT.exists(), "report.json not found"
    with REPORT.open() as f:
        return json.load(f)


def test_report_exists():
    """Success Criterion 1: report.json is created."""
    assert REPORT.exists()


def test_valid_json():
    """Success Criterion 2: report.json contains valid JSON."""
    load_report()


def test_required_fields():
    """Success Criterion 3: report.json contains all required fields."""
    report = load_report()

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_correct_values():
    """Success Criterion 4: report.json values correctly summarize access.log."""
    report = load_report()

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"