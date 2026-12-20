
import platform
import shutil
import os
import json
from datetime import datetime


def get_system_info():
    """Collect basic Linux system information."""

    info = {
        "timestamp": datetime.now().isoformat(),
        "os": platform.system(),
        "distribution": platform.platform(),
        "kernel": platform.release(),
        "architecture": platform.machine(),
        "cpu_count": os.cpu_count(),
    }

    return info


def get_memory_info():
    """Read memory information from /proc/meminfo."""

    memory = {}

    with open("/proc/meminfo", "r") as file:
        for line in file:
            key, value = line.split(":", 1)
            memory[key] = int(value.strip().split()[0])

    total = memory["MemTotal"]
    available = memory["MemAvailable"]

    return {
        "total_mb": round(total / 1024, 2),
        "available_mb": round(available / 1024, 2),
        "used_mb": round((total - available) / 1024, 2),
    }


def get_disk_info(path="/"):
    """Check disk capacity."""

    usage = shutil.disk_usage(path)

    return {
        "total_gb": round(usage.total / (1024 ** 3), 2),
        "used_gb": round(usage.used / (1024 ** 3), 2),
        "free_gb": round(usage.free / (1024 ** 3), 2),
        "free_percent": round(
            (usage.free / usage.total) * 100, 2
        ),
    }


def run_health_check():
    """Execute basic system QA checks."""

    system = get_system_info()
    memory = get_memory_info()
    disk = get_disk_info()

    results = []

    # Memory acceptance criterion: at least 1 GB available
    memory_pass = memory["available_mb"] >= 1024

    results.append({
        "test_id": "SYS-001",
        "test_name": "Available memory validation",
        "status": "PASS" if memory_pass else "FAIL",
        "actual": memory["available_mb"],
        "expected": ">= 1024 MB"
    })

    # Disk acceptance criterion: at least 10% free
    disk_pass = disk["free_percent"] >= 10

    results.append({
        "test_id": "SYS-002",
        "test_name": "Disk space validation",
        "status": "PASS" if disk_pass else "FAIL",
        "actual": disk["free_percent"],
        "expected": ">= 10%"
    })

    report = {
        "system_information": system,
        "memory": memory,
        "disk": disk,
        "test_results": results
    }

    os.makedirs("reports", exist_ok=True)

    with open("reports/health_report.json", "w") as file:
        json.dump(report, file, indent=4)

    return report


if __name__ == "__main__":

    report = run_health_check()

    print("\n===== LINUX SYSTEM QA REPORT =====")

    print("\nSystem:")
    for key, value in report["system_information"].items():
        print(f"{key}: {value}")

    print("\nMemory:", report["memory"])
    print("Disk:", report["disk"])

    print("\nTest Results:")

    for test in report["test_results"]:
        print(
            f'{test["test_id"]} | '
            f'{test["test_name"]} | '
            f'{test["status"]}'
        )





