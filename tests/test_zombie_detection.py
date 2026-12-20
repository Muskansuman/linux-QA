
import subprocess
import sys
import time

import psutil

from src.process_monitor import find_zombie_processes


def test_zombie_process_detection():
    process = subprocess.Popen([
        sys.executable,
        "-c",
        """
import os
import time

pid = os.fork()

if pid == 0:
    os._exit(0)

time.sleep(5)
os.waitpid(pid, 0)
"""
    ])

    try:
        # Give the child time to exit and become a zombie.
        deadline = time.monotonic() + 3
        detected = False

        while time.monotonic() < deadline:
            zombies = find_zombie_processes()

            if any(
                zombie["ppid"] == process.pid
                for zombie in zombies
            ):
                detected = True
                break

            time.sleep(0.1)

        assert detected, "Zombie child process was not detected"

    finally:
        process.terminate()
        process.wait(timeout=5)
