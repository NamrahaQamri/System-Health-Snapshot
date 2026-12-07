class AlertTracker:
    def __init__(self):
        self.failure_counts = {}
        self.active_alerts = set()

    def update(self, result):
        name = result["name"]
        status = result["status"]

        if status == "FAIL":
            self.failure_counts[name] = (
                self.failure_counts.get(name, 0) + 1
            )

            if self.failure_counts[name] >= 2:
                if name not in self.active_alerts:
                    self.active_alerts.add(name)
                    return f"ALERT: {name} failed twice consecutively."

        elif status == "OK":
            self.failure_counts[name] = 0

            if name in self.active_alerts:
                self.active_alerts.remove(name)
                return f"RECOVERED: {name} is OK again."

        else:
            self.failure_counts[name] = 0

        return None