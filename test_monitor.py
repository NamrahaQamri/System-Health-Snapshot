from unittest.mock import patch
from checks import DiskSpaceCheck, WebsiteCheck
from alerts import AlertTracker
import csv
import requests
from main import show_report


def test_disk_thresholds():
    check = DiskSpaceCheck(20)

    with patch("checks.shutil.disk_usage", return_value=(100, 70, 30)):
        assert check.run()["status"] == "OK"

    with patch("checks.shutil.disk_usage", return_value=(100, 85, 15)):
        assert check.run()["status"] == "WARN"

    with patch("checks.shutil.disk_usage", return_value=(100, 95, 5)):
        assert check.run()["status"] == "FAIL"

def test_alert_counter():
    tracker = AlertTracker()

    failed = {
        "name": "Test Website",
        "status": "FAIL"
    }

    healthy = {
        "name": "Test Website",
        "status": "OK"
    }

    assert tracker.update(failed) is None

    message = tracker.update(failed)
    assert message.startswith("ALERT:")

    assert tracker.update(failed) is None

    message = tracker.update(healthy)
    assert message.startswith("RECOVERED:")

    assert tracker.failure_counts["Test Website"] == 0

    assert tracker.update(failed) is None

def test_uptime_report(tmp_path, capsys):
    uptime_file = tmp_path / "uptime.csv"

    with open(uptime_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "timestamp", "url", "status_code",
            "response_ms", "status"
        ])

        writer.writerows([
            ["2026-12-07", "https://example.com", 200, 100, "OK"],
            ["2026-12-07", "https://example.com", 200, 300, "OK"],
            ["2026-12-07", "https://example.com", 200, 500, "WARN"],
            ["2026-12-07", "https://example.com", "", "", "FAIL"]
        ])

    with patch("main.Path") as mock_path:
        mock_path.return_value.parent = tmp_path
        show_report()

    output = capsys.readouterr().out

    assert "Total checks: 4" in output
    assert "Uptime: 75.00%" in output
    assert "Average response time: 300.00 ms" in output

def test_website_failure():
    check = WebsiteCheck(
        "https://example.com",
        5,
        2000
    )

    with patch(
        "checks.requests.get",
        side_effect=requests.exceptions.ConnectionError
    ):
        result = check.run()

    assert result["status"] == "FAIL"
    assert result["detail"] == "Connection error"
    assert result["status_code"] is None
    assert result["response_ms"] is None