
import subprocess
import time

from src.process_monitor import check_process


def test_running_process():
    process = subprocess.Popen(["sleep", "30"])

    try:
        time.sleep(0.2)

        result = check_process(process.pid)

        assert result["status"] == "PASS"
        assert result["process_info"]["running"] is True

    finally:
        process.terminate()
        process.wait(timeout=5)


def test_nonexistent_process():
    result = check_process(99999999)

    assert result["status"] == "FAIL"
    assert "does not exist" in result["message"]
