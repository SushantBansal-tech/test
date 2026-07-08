import json
from pathlib import Path

REPORT = Path("/app/report.json")

def load_report():
    assert REPORT.exists(), "report.json not found"
    return json.loads(REPORT.read_text())

def test_total_requests():
    report = load_report()
    assert report["total_requests"] == 6

def test_unique_ips():
    report = load_report()
    assert report["unique_ips"] == 3

def test_status_counts():
    report = load_report()
    assert report["status_counts"] == {
        "200": 5,
        "401": 1,
    }

def test_top_path():
    report = load_report()
    assert report["top_path"] == "/index.html"

def test_top_ip():
    report = load_report()
    assert report["top_ip"] == "192.168.0.1"