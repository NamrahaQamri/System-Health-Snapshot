import argparse
import json
from pathlib import Path
from datetime import datetime
from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck
from config import load_config

COLORS = {
    "OK": "\033[92m",
    "WARN": "\033[93m",
    "FAIL": "\033[91m"
}

RESET = "\033[0m"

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
def main():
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

    print("===== SYSTEM HEALTH MONITOR =====")
    print()

    results = []

    for check in checks:
        result = check.run()
        results.append(result)

        color = COLORS.get(result["status"], RESET)
        print(f"{color}[{result['status']}] {result['name']}{RESET}")
        print(f"Detail: {result['detail']}")
        print()

    save_history(results)
    print("Results saved to history.json")
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()

    if args.summary:
        show_summary()
    else:
        main()