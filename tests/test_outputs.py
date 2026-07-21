import json
from pathlib import Path


def load_report():
    report = Path("/app/report.json")
    assert report.exists(), "Expected /app/report.json to exist."
    return json.loads(report.read_text())


def test_total_requests():
    """Success Criterion 1: The report contains the correct total request count."""
    data = load_report()
    assert data["total_requests"] == 6


def test_unique_ips():
    """Success Criterion 2: The report contains the correct number of unique client IP addresses."""
    data = load_report()
    assert data["unique_ips"] == 3


def test_top_path():
    """Success Criterion 3: The report contains the most requested path."""
    data = load_report()
    assert data["top_path"] == "/index.html"