# System Health Snapshot

## Project Overview

System Health Snapshot is a Python-based command-line tool that monitors disk storage, calculates folder sizes, and identifies the largest files within a selected directory.

The program generates a timestamped system health report and automatically maintains a log of previous scans.

## Features

- Displays total, used, and free disk storage.
- Provides a warning when free disk space falls below 10 GB.
- Calculates the total size of a selected folder.
- Identifies the five largest files in a directory.
- Converts file sizes into human-readable units.
- Generates a timestamped system health report.
- Automatically saves a one-line summary of each scan.
- Allows users to select a custom folder or scan the current directory.

## Technologies Used

- Python 3
- Visual Studio Code

### Python Libraries

- shutil
- os
- pathlib
- datetime
- io
- contextlib

All libraries are part of Python's standard library. No additional packages are required.

## Project Structure

    System Health Snapshot/
    ├── monitor.py
    ├── health_log.txt
    └── README.md

## How to Run

1. Make sure Python 3 is installed.
2. Open the project folder in a terminal.
3. Run the following command on Windows:

   `py monitor.py`

4. Enter the path of the folder you want to scan, or press Enter to scan the current directory.

## Log File

The program automatically appends the timestamp, free disk percentage, and scanned folder size to health_log.txt after each successful run.

## Learning Outcomes

Through this project, I gained practical experience with:

- Python functions
- Loops and conditional statements
- Lists and tuples
- File and directory handling
- Exception handling
- String formatting
- Working with Python's standard library
- Debugging and error resolution

## Future Improvements

- CPU and RAM usage monitoring
- Graphical user interface
- Automatic scheduled scans
- Storage usage visualizations

## Author

Developed as a beginner Python project to explore system monitoring and automation.
---

## Week 2: Configurable Checks with Classes

### Project Overview

This milestone upgrades the System Health Snapshot
project into a configurable, object-oriented system
monitoring tool.

### Features

- Object-oriented programming using a base class
  and three subclasses.
- Disk space monitoring.
- Folder size monitoring.
- Largest file detection.
- Configurable thresholds through JSON.
- Colour-coded OK, WARN and FAIL statuses.
- Timestamped history of the last 50 monitoring runs.
- Summary of recorded system health failures.

### Project Files

- `checks.py` - Contains the monitoring classes.
- `config.json` - Stores thresholds and folders.
- `config.py` - Loads configuration settings.
- `main.py` - Executes the monitoring program.
- `history.json` - Stores previous monitoring results.
- `monitor.py` - Original Week 1 implementation.

### How to Run

Run the system health monitor:

```bash
python main.py
```

View the recorded failure summary:

```bash
python main.py --summary
```

### Status Indicators

- OK: System health is within acceptable limits.
- WARN: A configured threshold has been crossed.
- FAIL: A critical threshold has been crossed.

### Technologies and Concepts Used

- Python
- Object-Oriented Programming (OOP)
- Classes and Inheritance
- JSON File Handling
- Exception Handling
- ANSI Colour Codes
- Command-Line Arguments
- File System Monitoring

### Learning Outcomes

Through this milestone, I learned how to transform
a function-based Python script into a modular,
configurable monitoring application using
object-oriented programming and structured data storage.

Developed as part of the SkillMe Python Virtual Internship.

---

## Week 3 – Website Uptime Monitoring with Requests

### Overview

In Week 3, the System Health Snapshot project was extended to include website availability monitoring, HTTP response time measurement, network exception handling, and historical uptime reporting.

### Features Implemented

- Website monitoring using the Python `requests` library.
- Configurable website URLs, request timeouts, and response time thresholds.
- HTTP status code detection.
- Response time measurement in milliseconds.
- OK, WARN, and FAIL status classification.
- Exception handling for timeouts, connection errors, and other request failures.
- Integration with existing system health checks.
- Persistent website monitoring records using `uptime.csv`.
- Website uptime percentage and average successful response time calculations.

### Installation

Install the required dependency:

```bash
python -m pip install -r requirements.txt
```

### Usage

Run system health and website monitoring:

```bash
python main.py
```

View historical system health summary:

```bash
python main.py --summary
```

View website uptime report:

```bash
python main.py --report
```

### Website Status Classification

| Status | Description |
|---|---|
| OK | Successful HTTP response within the configured response time threshold. |
| WARN | Successful HTTP response exceeding the configured threshold. |
| FAIL | Unsuccessful HTTP status code, timeout, or network error. |

### New and Updated Files

- `checks.py` – Added the WebsiteCheck subclass.
- `config.json` – Added website URLs and monitoring thresholds.
- `main.py` – Integrated website monitoring, CSV logging, and uptime reporting.
- `requirements.txt` – Contains the required external dependency.
- `test_requests.py` – Initial HTTP request testing script.
- `uptime.csv` – Stores historical website monitoring results.

### Testing and Validation

- Tested successful HTTP requests.
- Tested invalid website URLs.
- Tested slow-response detection using a reduced response time threshold.
- Tested network failure handling using a reduced timeout.
- Verified CSV record accumulation.
- Verified uptime percentage calculations.
- Verified compatibility with previous system health monitoring features.

### Uptime Calculation

Uptime (%) = (Successful Checks / Total Checks) × 100

Both OK and WARN statuses are considered successful checks because the website remains accessible.

Average response time is calculated using successful requests only.

Uptime represents recorded monitoring samples rather than continuous website availability. Historical records also include deliberately induced failures from functionality testing.

### Skills Developed

- HTTP requests and status codes
- Network exception handling
- Object-oriented programming
- CSV file handling
- JSON configuration management
- Command-line interfaces
- Performance measurement
- Historical data analysis
- Software testing and debugging

### Internship

Python Virtual Internship – SkillMe

**Week 3: Website Uptime Checks with Requests**
