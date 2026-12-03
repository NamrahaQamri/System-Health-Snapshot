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