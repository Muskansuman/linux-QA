
import psutil
import shutil


def get_memory_info():
    """Collect physical memory information."""

    memory = psutil.virtual_memory()
    swap = psutil.swap_memory()

    return {
        "total_mb": round(memory.total / (1024 ** 2), 2),
        "available_mb": round(memory.available / (1024 ** 2), 2),
        "used_percent": memory.percent,
        "swap_total_mb": round(swap.total / (1024 ** 2), 2),
        "swap_used_mb": round(swap.used / (1024 ** 2), 2),
        "swap_percent": swap.percent,
    }


def get_disk_info(path="/"):
    """Collect filesystem capacity information."""

    usage = shutil.disk_usage(path)

    used_percent = (usage.used / usage.total) * 100
    free_percent = (usage.free / usage.total) * 100

    return {
        "total_gb": round(usage.total / (1024 ** 3), 2),
        "used_gb": round(usage.used / (1024 ** 3), 2),
        "free_gb": round(usage.free / (1024 ** 3), 2),
        "used_percent": round(used_percent, 2),
        "free_percent": round(free_percent, 2),
    }


def run_resource_checks():
    """Execute resource acceptance tests."""

    memory = get_memory_info()
    disk = get_disk_info()

    results = []

    # At least 1 GB RAM should be available.
    results.append({
        "test_id": "RES-001",
        "test_name": "Available RAM validation",
        "actual": memory["available_mb"],
        "expected": ">= 1024 MB",
        "status": (
            "PASS" if memory["available_mb"] >= 1024 else "FAIL"
        )
    })

    # Disk usage must be below 90%.
    results.append({
        "test_id": "RES-002",
        "test_name": "Disk usage validation",
        "actual": disk["used_percent"],
        "expected": "< 90%",
        "status": (
            "PASS" if disk["used_percent"] < 90 else "FAIL"
        )
    })

    # Swap usage should remain below 80%, when swap is configured.
    swap_ok = (
        memory["swap_total_mb"] == 0
        or memory["swap_percent"] < 80
    )

    results.append({
        "test_id": "RES-003",
        "test_name": "Swap usage validation",
        "actual": memory["swap_percent"],
        "expected": "< 80% when swap is configured",
        "status": "PASS" if swap_ok else "FAIL"
    })

    return {
        "memory": memory,
        "disk": disk,
        "test_results": results
    }


if __name__ == "__main__":

    report = run_resource_checks()

    print("\n===== RESOURCE QA REPORT =====")

    print("\nMemory:")
    for key, value in report["memory"].items():
        print(f"{key}: {value}")

    print("\nDisk:")
    for key, value in report["disk"].items():
        print(f"{key}: {value}")

    print("\nQA Results:")
    for result in report["test_results"]:
        print(
            f'{result["test_id"]} | '
            f'{result["test_name"]} | '
            f'{result["status"]}'
        )

