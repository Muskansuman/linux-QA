
import subprocess


def get_service_status(service_name):
    """Get the active state of a systemd service."""

    result = subprocess.run(
        ["systemctl", "is-active", service_name],
        capture_output=True,
        text=True
    )

    return result.stdout.strip()


def check_service(service_name):
    """Validate whether a service is active."""

    status = get_service_status(service_name)

    return {
        "test_id": "SVC-001",
        "service": service_name,
        "actual": status,
        "expected": "active",
        "status": "PASS" if status == "active" else "FAIL"
    }


if __name__ == "__main__":

    result = check_service("linux-qa.service")

    print("\n===== SERVICE QA REPORT =====")
    print(result)
