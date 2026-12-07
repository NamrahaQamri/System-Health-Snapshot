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

---

## Week 4 – Scheduled Monitoring, Alerts and Tests

### Overview

In Week 4, PySentinel was extended into an automated monitoring application with scheduled checks, consecutive failure detection, persistent alert logging, an automatically refreshing HTML status dashboard, and automated software testing.

### Features Implemented

- Scheduled monitoring through watch mode.
- Configurable monitoring intervals.
- Graceful shutdown using Ctrl+C.
- Consecutive failure tracking for individual checks.
- Alerts after two consecutive failures.
- Duplicate alert prevention.
- Recovery notifications when failed checks return to OK.
- Persistent alert logging in `alerts.log`.
- Automatically generated HTML status dashboard.
- Colour-coded monitoring statuses.
- Automatic dashboard refresh every five seconds.
- Configuration reloading during each monitoring round.
- Automated testing using pytest and unittest.mock.

### Installation

```bash
python -m pip install -r requirements.txt
```

### Usage

Run all monitoring checks once:

```bash
python main.py
```

Start scheduled monitoring with a 60-second delay between rounds:

```bash
python main.py watch --every 60
```

Start monitoring with a shorter interval for demonstration:

```bash
python main.py watch --every 5
```

Press Ctrl+C to stop watch mode safely.

View system health summary:

```bash
python main.py --summary
```

View website uptime report:

```bash
python main.py --report
```

Open the HTML dashboard on Windows:

```bash
start status.html
```

### Configuration Options

| Option | Description |
|---|---|
| min_free_percent | Minimum free disk space percentage |
| max_folder_mb | Folder size threshold in MB |
| max_file_mb | Large file size threshold in MB |
| folders | Directories to monitor |
| timeout_seconds | HTTP request connection/read timeout |
| slow_response_ms | Slow website response threshold |
| sites | Website URLs to monitor |
| --every | Delay between monitoring rounds in seconds |

### Alert System

An alert is generated when a check fails twice consecutively. Duplicate alerts are suppressed while the alert remains active.

When an alerted check returns to OK, a RECOVERED notification is generated.

Alert messages are displayed in the terminal and appended to `alerts.log`.

Failure counters are maintained throughout the current watch session.

### HTML Status Dashboard

The automatically generated `status.html` displays:

- System health and website checks
- Green OK statuses
- Yellow WARN statuses
- Red FAIL statuses
- Last-checked timestamps

The dashboard is regenerated after every completed monitoring round and refreshes in the browser every five seconds.

### Automated Testing

Run the automated tests:

```bash
python -m pytest test_monitor.py -v
```

| Test | Result |
|---|---|
| Disk threshold logic | PASSED |
| Consecutive failure counter and recovery | PASSED |
| Uptime report calculations | PASSED |
| Mock website connection failure | PASSED |

All four automated tests passed successfully.

### New and Updated Files

- `alerts.py` – Consecutive failure tracking and recovery detection.
- `dashboard.py` – HTML status dashboard generation.
- `main.py` – Scheduled monitoring and feature integration.
- `alerts.log` – Persistent alert records.
- `status.html` – Generated monitoring dashboard.
- `test_monitor.py` – Automated software tests.
- `requirements.txt` – Updated project dependencies.

### Skills Developed

- Scheduled task execution
- Exception and interrupt handling
- State management
- Alerting and logging
- HTML and CSS generation
- Automated software testing
- Mocking external dependencies
- Software integration

### Internship

Python Virtual Internship – SkillMe

**Week 4: Scheduled Monitoring, Alerts and Tests**

### Week 4 – Project Screenshots

#### Scheduled Monitoring and Alerts

![Watch Mode and Alerts](Screenshots/watch_alerts.png)

#### HTML Status Dashboard

![PySentinel Dashboard](Screenshots/status_dashboard.png)

#### Automated Test Results

![Pytest Results](Screenshots/pytest_results.png)
