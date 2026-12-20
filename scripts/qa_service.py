
import time
from datetime import datetime

LOG_FILE = "/tmp/linux_qa_service.log"

while True:
    timestamp = datetime.now().isoformat()

    with open(LOG_FILE, "a") as file:
        file.write(f"{timestamp} - QA service running\n")

    time.sleep(10)
