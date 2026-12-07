import argparse
import json
import csv
import time
from pathlib import Path
from datetime import datetime
from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck, WebsiteCheck
from config import load_config
from alerts import AlertTracker
from dashboard import generate_dashboard

COLORS = {
    "OK": "\033[92m",
    "WARN": "\033[93m",
    "FAIL": "\033[91m"
}

RESET = "\033[0m"

def save_uptime(results):
    uptime_path = Path(__file__).parent / "uptime.csv"

    new_file = not uptime_path.exists() or uptime_path.stat().st_size == 0

    with open(uptime_path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if new_file:
            writer.writerow([
                "timestamp",
                "url",
                "status_code",
                "response_ms",
                "status"
            ])

        for result in results:
            if "url" in result:
                writer.writerow([
                    datetime.now().isoformat(timespec="seconds"),
                    result["url"],
                    result["status_code"],
                    result["response_ms"],
                    result["status"]
                ])
def save_history(results):
    history_path = Path(__file__).parent / "history.json"

    if history_path.exists():
        with open(history_path, "r", encoding="utf-8") as file:
            history = json.load(file)
    else:
        history = []

    history.append({
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "results": results
    })

    history = history[-50:]

    with open(history_path, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

def show_summary():
    history_path = Path(__file__).parent / "history.json"

    if not history_path.exists():
        print("No history available.")
        return

    with open(history_path, "r", encoding="utf-8") as file:
        history = json.load(file)

    failures = {}

    for entry in history:
        for result in entry["results"]:
            if result["status"] == "FAIL":
                name = result["name"]
                failures[name] = failures.get(name, 0) + 1

    print("===== SYSTEM HEALTH SUMMARY =====")
    print(f"Total recorded runs: {len(history)}")
    print()

    if not failures:
        print("No failures recorded.")
    else:
        print("Recorded failures:")

        for name, count in sorted(
            failures.items(),
            key=lambda item: item[1],
            reverse=True
        ):
            print(f"{name}: {count} failure(s)")
def show_report():
    uptime_path = Path(__file__).parent / "uptime.csv"

    if not uptime_path.exists():
        print("No uptime records available.")
        return

    sites = {}

    with open(uptime_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            url = row["url"]

            if url not in sites:
                sites[url] = {
                    "total": 0,
                    "successful": 0,
                    "response_times": []
                }

            sites[url]["total"] += 1

            if row["status"] in ("OK", "WARN"):
                sites[url]["successful"] += 1

                if row["response_ms"]:
                    sites[url]["response_times"].append(
                        float(row["response_ms"])
                    )

    print("===== WEBSITE UPTIME REPORT =====")
    print()

    for url, data in sites.items():
        uptime = data["successful"] / data["total"] * 100
        times = data["response_times"]

        print(f"Website: {url}")
        print(f"Total checks: {data['total']}")
        print(f"Uptime: {uptime:.2f}%")

        if times:
            average = sum(times) / len(times)
            print(f"Average response time: {average:.2f} ms")
        else:
            print("Average response time: N/A")

        print()
def main(tracker=None):
    settings = load_config()

    checks = [
        DiskSpaceCheck(settings["min_free_percent"])
    ]

    for folder in settings["folders"]:
        checks.append(
            FolderSizeCheck(folder, settings["max_folder_mb"])
        )

        checks.append(
            LargeFileCheck(folder, settings["max_file_mb"])
        )

    for site in settings["sites"]:
        checks.append(
            WebsiteCheck(
                site,
                settings["timeout_seconds"],
                settings["slow_response_ms"]
            )
        )
    print("===== SYSTEM HEALTH MONITOR =====")
    print()

    results = []

    for check in checks:
        result = check.run()
        results.append(result)
                
        if tracker is not None:
            message = tracker.update(result)

            if message:
                save_alert(message)

        color = COLORS.get(result["status"], RESET)
        print(f"{color}[{result['status']}] {result['name']}{RESET}")
        print(f"Detail: {result['detail']}")
        print()

    save_history(results)
    print("Results saved to history.json")
    
    save_uptime(results)
    print("Website results saved to uptime.csv")
    
    generate_dashboard(results)
    print("Dashboard updated: status.html")
def save_alert(message):
    alert_path = Path(__file__).parent / "alerts.log"

    timestamp = datetime.now().isoformat(timespec="seconds")
    entry = f"[{timestamp}] {message}"

    if message.startswith("ALERT"):
        color = COLORS["FAIL"]
    else:
        color = COLORS["OK"]

    print(f"{color}{entry}{RESET}")

    with open(alert_path, "a", encoding="utf-8") as file:
        file.write(entry + "\n")
def watch(every):
    print("===== PYSENTINEL WATCH MODE =====")
    print(f"Monitoring interval: {every} seconds")
    print("Press Ctrl+C to stop monitoring.")
    print()

    round_number = 0
    tracker = AlertTracker()

    try:
        while True:
            round_number += 1

            print(f"===== ROUND {round_number} =====")
            print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
            print()

            main(tracker)

            print(f"Next check in {every} seconds...")
            print()

            time.sleep(every)

    except KeyboardInterrupt:
        print()
        print("Watch mode stopped successfully.")
if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("mode", nargs="?", choices=["watch"])
    parser.add_argument("--every", type=int, default=60)
    parser.add_argument("--summary", action="store_true")
    parser.add_argument("--report", action="store_true")

    args = parser.parse_args()

    if args.every <= 0:
        parser.error("--every must be greater than zero")

    if args.summary:
        show_summary()
    elif args.report:
        show_report()
    elif args.mode == "watch":
        watch(args.every)
    else:
        main()