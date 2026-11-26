import shutil
from pathlib import Path
home = Path.home()
import io
from contextlib import redirect_stdout
from datetime import datetime
import os

folder_input = input("Enter the folder path to scan (press Enter for current folder): ").strip()

if folder_input:
    scan_folder = Path(folder_input)
else:
    scan_folder = Path.cwd()

GB = 1024 ** 3

def disk_usage(path):
    total, used, free = shutil.disk_usage(path)

    total_gb = total / GB
    used_gb = used / GB
    free_gb = free / GB

    return total_gb, used_gb, free_gb
Total_GB, Used_GB, Free_GB = disk_usage("C:\\")

def folder_size(path):
    total_size = 0

    for root, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)

            try:
                total_size += os.path.getsize(file_path)
            except OSError:
                continue

    return total_size

scanned_folder_size = folder_size(scan_folder)

def largest_files(path, n):
    files = []

    for root, dirs, filenames in os.walk(path):
        for filename in filenames:
            filepath = os.path.join(root, filename)

            try:
                size = os.path.getsize(filepath)
                files.append((size, filepath))
            except OSError:
                continue

    files.sort(reverse=True)

    return files[:n]
    
largest_files_list = largest_files(scan_folder, 5)
    
def human_size(num_bytes):
    if num_bytes < 1024:
        return str(num_bytes) + " B"

    elif num_bytes < 1024 ** 2:
        return str(round(num_bytes / 1024, 1)) + " KB"

    elif num_bytes < 1024 ** 3:
        return str(round(num_bytes / (1024 ** 2), 1)) + " MB"

    else:
        return str(round(num_bytes / (1024 ** 3), 1)) + " GB"

def generate_report():
    print("\n========== SYSTEM HEALTH REPORT ==========")
    print("Generated:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    print("\nDISK STORAGE")
    print("Total:", round(Total_GB, 2), "GB")
    print("Used:", round(Used_GB, 2), "GB")
    print("Free:", round(Free_GB, 2), "GB")
    if Free_GB < 10:
        print("WARNING: Low disk space!")
    else:
        print("Disk space is sufficient.")

    print("\nFOLDER SIZE")
    print("Folder scanned:", scan_folder)
    print("Total size:", human_size(scanned_folder_size))

    print("\nTOP 5 LARGEST FILES")
    for size, filepath in largest_files_list:
        print(filepath, "-", human_size(size))

    print("\n==========================================")

report = io.StringIO()

with redirect_stdout(report):
    generate_report()

report_text = report.getvalue()

print(report_text)

free_percent = (Free_GB / Total_GB) * 100

with open("health_log.txt", "a", encoding="utf-8") as log_file:  
    log_file.write(f"{datetime.now():%y-%m-%d %H:%M:%S} | Free disk: {free_percent:.1f}% | Folder size: {human_size(scanned_folder_size)}\n")
      