
from src.resource_monitor import (
    get_memory_info,
    get_disk_info,
    run_resource_checks,
)


def test_memory_information():
    memory = get_memory_info()

    assert memory["total_mb"] > 0
    assert memory["available_mb"] >= 0
    assert 0 <= memory["used_percent"] <= 100


def test_disk_information():
    disk = get_disk_info("/")

    assert disk["total_gb"] > 0
    assert disk["free_gb"] >= 0
    assert 0 <= disk["used_percent"] <= 100


def test_resource_check_results():
    report = run_resource_checks()

    assert len(report["test_results"]) == 3

    for result in report["test_results"]:
        assert result["status"] in ["PASS", "FAIL"]


from unittest.mock import patch

from src.resource_monitor import run_resource_checks


def test_low_memory_should_fail():
    fake_memory = {
        "total_mb": 8192,
        "available_mb": 700,
        "used_percent": 91.5,
        "swap_total_mb": 4096,
        "swap_used_mb": 100,
        "swap_percent": 2.44,
    }

    fake_disk = {
        "total_gb": 100,
        "used_gb": 50,
        "free_gb": 50,
        "used_percent": 50,
        "free_percent": 50,
    }

    with patch(
        "src.resource_monitor.get_memory_info",
        return_value=fake_memory
    ), patch(
        "src.resource_monitor.get_disk_info",
        return_value=fake_disk
    ):
        report = run_resource_checks()

    results = {
        result["test_id"]: result["status"]
        for result in report["test_results"]
    }

    assert results["RES-001"] == "FAIL"
    assert results["RES-002"] == "PASS"
    assert results["RES-003"] == "PASS"
