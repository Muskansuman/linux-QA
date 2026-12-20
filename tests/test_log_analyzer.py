
from src.log_analyzer import analyze_log_file

def test_log_with_error_should_fail():
    result = analyze_log_file("logs/test_application.log")

    assert result["status"] == "FAIL"
    assert result["error_count"] == 1
    assert result["warning_count"] == 1


def test_missing_log_file_should_fail():
    result = analyze_log_file("logs/nonexistent.log")

    assert result["status"] == "FAIL"
    assert "not found" in result["message"].lower()


def test_clean_log_should_pass(tmp_path):
    clean_log = tmp_path / "clean.log"
    clean_log.write_text(
        "INFO Application started\n"
        "INFO Health check passed\n"
    )

    result = analyze_log_file(str(clean_log))

    assert result["status"] == "PASS"
    assert result["error_count"] == 0
