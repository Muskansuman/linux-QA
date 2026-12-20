
from unittest.mock import patch

from src.service_monitor import check_service


def test_running_service():
    with patch(
        "src.service_monitor.get_service_status",
        return_value="active"
    ):
        result = check_service("linux-qa.service")

    assert result["status"] == "PASS"


def test_stopped_service():
    with patch(
        "src.service_monitor.get_service_status",
        return_value="inactive"
    ):
        result = check_service("linux-qa.service")

    assert result["status"] == "FAIL"


def test_failed_service():
    with patch(
        "src.service_monitor.get_service_status",
        return_value="failed"
    ):
        result = check_service("linux-qa.service")

    assert result["status"] == "FAIL"
