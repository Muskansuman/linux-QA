# Linux System Health & QA Automation Framework

A hands-on Linux QA automation project built using **Ubuntu, Python, Bash, Pytest, psutil, and systemd**.

This project demonstrates practical Linux system monitoring, process validation, resource checking, service lifecycle testing, and log analysis through automated QA tests.

The objective is to develop practical skills in Linux system testing, debugging, automation, and embedded Linux QA.

---

## Project Objectives

- Monitor Linux system health and operating-system information.
- Validate running and non-running processes.
- Monitor memory, swap, and disk resources.
- Test systemd service lifecycle and status.
- Analyse application logs and identify errors and warnings.
- Automate QA checks using Python and Pytest.
- Practise fault injection and failure detection.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Ubuntu Linux | Test environment |
| Python 3 | QA automation |
| Pytest | Automated testing |
| psutil | Process and system monitoring |
| Bash | Linux commands and scripting |
| systemd | Service lifecycle testing |
| journalctl | System log inspection |
| Git | Version control |

---

## Project Structure

```text
linux_qa_project/
│
├── src/
│   ├── system_health.py
│   ├── process_monitor.py
│   ├── resource_monitor.py
│   ├── service_monitor.py
│   └── log_analyzer.py
│
├── tests/
│   ├── test_process_monitor.py
│   ├── test_resource_monitor.py
│   ├── test_service_monitor.py
│   └── test_log_analyzer.py
│
├── scripts/
│   └── qa_service.py
│
├── logs/
│   └── test_application.log
│
├── reports/
│
├── README.md
└── .gitignore
```

---

## Implemented QA Stages

### Stage 1 — Linux System Health Monitoring

Collected and analysed Linux system information.

**Areas covered:**
- Operating system and kernel information.
- CPU information.
- RAM availability.
- Disk usage.
- System uptime.
- Basic system health validation.

**Example commands:**

```bash
uname -a
cat /etc/os-release
lscpu
free -h
df -h
uptime
```

### Stage 2 — Process Monitoring QA

Implemented process monitoring using Python and psutil.

**Areas covered:**
- Process ID validation.
- Process name and status.
- CPU and memory information.
- Running process validation.
- Non-existent process detection.
- Process lifecycle testing.

**Example command:**

```bash
python3 src/process_monitor.py
```

### Stage 3 — Memory and Disk Resource Validation

Implemented system resource monitoring and validation.

**Areas covered:**
- Available RAM monitoring.
- Memory usage percentage.
- Swap usage monitoring.
- Disk capacity and free space.
- Resource threshold validation.
- Mock-based fault injection for low-memory conditions.

**Example command:**

```bash
python3 -m pytest tests/test_resource_monitor.py -v
```

### Stage 4 — systemd Service Lifecycle Testing

Created a custom Linux QA service and tested its lifecycle using systemd.

**Areas covered:**
- Service creation.
- Service start and stop.
- Active and failed service detection.
- Service enablement at boot.
- Service status validation.
- Automated service QA tests.

**Example commands:**

```bash
sudo systemctl start linux-qa.service
systemctl status linux-qa.service
sudo systemctl stop linux-qa.service
sudo systemctl enable linux-qa.service
```

### Stage 5 — Linux Log Analysis and Debugging

Developed a Python log analyser to detect errors and warnings.

**Areas covered:**
- Application log inspection.
- Error detection.
- Warning detection.
- Missing log file detection.
- Log-based PASS/FAIL validation.
- Automated testing using Pytest.
- Failure simulation through injected log messages.

**Example commands:**

```bash
cat /tmp/linux_qa_service.log

sudo journalctl -u linux-qa.service -n 30 --no-pager

python3 src/log_analyzer.py

python3 -m pytest tests/test_log_analyzer.py -v
```

---

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd linux_qa_project
```

### 2. Install dependencies

```bash
sudo apt update
sudo apt install python3 python3-pip python3-psutil
```

Install Pytest if it is not already installed:

```bash
python3 -m pip install pytest
```

### 3. Run the QA tests

Run all automated tests:

```bash
python3 -m pytest -v
```

Run an individual test module:

```bash
python3 -m pytest tests/test_log_analyzer.py -v
```

---

## QA Test Result Expectations

The framework uses PASS/FAIL results to identify whether a system condition meets its defined validation criteria.

| Test ID | Validation |
|---|---|
| SYS-001 | Available RAM threshold |
| SYS-002 | Disk free-space threshold |
| PROC-001 | Process running validation |
| RES-001 | Available memory validation |
| RES-002 | Disk usage validation |
| RES-003 | Swap usage validation |
| SVC-001 | systemd service active status |
| SVC-002 | systemd service enabled status |
| LOG-001 | Application log error detection |

---

## Learning Outcomes

Through this project, I have practised:

- Linux command-line operations.
- Linux system monitoring.
- Python-based QA automation.
- Process and resource validation.
- systemd service management.
- Linux log analysis and debugging.
- Writing automated test cases with Pytest.
- Fault injection and negative testing.
- Git version control.

---

## Future Enhancements

The project will continue to expand with additional QA capabilities:

- Stage 6: Linux networking and connectivity testing.
- Stage 7: Integration of all modules into a unified QA framework.
- Stage 8: Fault injection and recovery testing.
- Stage 9: Automated HTML and JSON QA reporting.
- Embedded Linux testing.
- NVIDIA Jetson Orin system monitoring and QA.

---

## Author

**Linux QA Automation Learning Project**

Built as a practical learning project to develop skills in Linux QA, embedded Linux testing, and system-level automation.

---

## License

This project is intended for educational and learning purposes.
