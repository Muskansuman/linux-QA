
from pathlib import Path

def analyze_log_file(log_path):
    path = Path(log_path)

    if not path.exists():
        return {
            "test_id": "LOG-001",
            "status": "FAIL",
            "message": f"Log file not found: {log_path}"
        }

    lines = path.read_text(errors="replace").splitlines()

    error_lines = [
        line for line in lines
        if "ERROR" in line.upper()
    ]

    warning_lines = [
        line for line in lines
        if "WARNING" in line.upper() or "WARN" in line.upper()
    ]

    return {
        "test_id": "LOG-001",
        "status": "FAIL" if error_lines else "PASS",
        "total_lines": len(lines),
        "error_count": len(error_lines),
        "warning_count": len(warning_lines),
        "errors": error_lines,
        "warnings": warning_lines
    }


if __name__ == "__main__":
    result = analyze_log_file("/tmp/linux_qa_service.log")
    print(result)

