
import subprocess
import time
import psutil


def test_cpu_intensive_process():
    process = subprocess.Popen(
        ["python3", "-c", "while True: pass"]
    )

    try:
        monitored = psutil.Process(process.pid)

        # Prime the CPU measurement
        monitored.cpu_percent(interval=None)

        # Measure CPU usage over one second
        cpu_usage = monitored.cpu_percent(interval=1)

        print(f"CPU usage: {cpu_usage}%")

        assert cpu_usage > 0

    finally:
        process.terminate()
        process.wait(timeout=5)
