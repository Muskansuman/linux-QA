
import psutil


def get_process_info(pid):
    """Return basic information about a process."""

    try:
        process = psutil.Process(pid)

        return {
            "pid": process.pid,
            "name": process.name(),
            "status": process.status(),
            "cpu_percent": process.cpu_percent(interval=0.5),
            "memory_mb": round(
                process.memory_info().rss / (1024 * 1024), 2
            ),
            "running": process.is_running(),
        }

    except psutil.NoSuchProcess:
        return None


def check_process(pid):
    """Perform a basic process QA check."""

    info = get_process_info(pid)

    if info is None:
        return {
            "test_id": "PROC-001",
            "status": "FAIL",
            "message": f"Process {pid} does not exist",
        }

    return {
        "test_id": "PROC-001",
        "status": "PASS" if info["running"] else "FAIL",
        "message": f"Process {pid} is running",
        "process_info": info,
    }


def find_zombie_processes():
    """Find zombie processes on the system."""

    zombies = []

    for process in psutil.process_iter(
        ["pid", "ppid", "name", "status"]
    ):
        try:
            if process.info["status"] == psutil.STATUS_ZOMBIE:
                zombies.append({
                    "pid": process.info["pid"],
                    "ppid": process.info["ppid"],
                    "name": process.info["name"],
                    "status": process.info["status"],
                })

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return zombies

if __name__ == "__main__":
    zombies = find_zombie_processes()

    print("Zombie process count:", len(zombies))

    for zombie in zombies:
        print(zombie)
