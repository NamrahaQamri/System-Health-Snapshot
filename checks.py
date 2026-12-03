import shutil
from pathlib import Path

class Check:
    def __init__(self, name):
        self.name = name

    def run(self):
        return {
            "name": self.name,
            "status": "OK",
            "detail": "Check completed"
        }


class DiskSpaceCheck(Check):
    def __init__(self, min_free_percent):
        super().__init__("Disk Space")
        self.min_free_percent = min_free_percent

    def run(self):
        total, used, free = shutil.disk_usage("/")
        free_percent = (free / total) * 100

        if free_percent < self.min_free_percent / 2:
            status = "FAIL"
        elif free_percent < self.min_free_percent:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"{free_percent:.2f}% free storage"
        }

class FolderSizeCheck(Check):
    def __init__(self, folder, max_folder_mb):
        super().__init__(f"Folder Size - {folder}")
        self.folder = Path(folder).expanduser()
        self.max_folder_mb = max_folder_mb

    def run(self):
        total_size = 0

        if not self.folder.is_dir():
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": "Folder not found"
            }

        for file in self.folder.rglob("*"):
            try:
                if file.is_file():
                    total_size += file.stat().st_size
            except OSError:
                continue

        size_mb = total_size / (1024 ** 2)

        if size_mb > self.max_folder_mb * 2:
            status = "FAIL"
        elif size_mb > self.max_folder_mb:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"{size_mb:.2f} MB"
        }

class LargeFileCheck(Check):
    def __init__(self, folder, max_file_mb):
        super().__init__(f"Large File - {folder}")
        self.folder = Path(folder).expanduser()
        self.max_file_mb = max_file_mb

    def run(self):
        largest_file = None
        largest_size = 0

        if not self.folder.is_dir():
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": "Folder not found"
            }

        for file in self.folder.rglob("*"):
            try:
                if file.is_file():
                    size = file.stat().st_size

                    if size > largest_size:
                        largest_size = size
                        largest_file = file

            except OSError:
                continue

        size_mb = largest_size / (1024 ** 2)

        if size_mb > self.max_file_mb * 2:
            status = "FAIL"
        elif size_mb > self.max_file_mb:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"{largest_file.name if largest_file else 'No non-empty files'} - {size_mb:.2f} MB"
        }
