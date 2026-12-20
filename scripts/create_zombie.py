
import os
import time

pid = os.fork()

if pid == 0:
    # Child process exits immediately
    os._exit(0)

else:
    # Parent deliberately does not call wait()
    print(f"Parent PID: {os.getpid()}")
    print(f"Child PID: {pid}")
    print("Child exited. Parent is not collecting its status.")
    print("A zombie should now be visible.")

    time.sleep(60)

    # Collect the child's exit status before parent exits
    os.waitpid(pid, 0)
    print("Child status collected. Zombie removed.")
