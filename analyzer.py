import re
from collections import Counter

class BoxLogAnalyzer:
    def __init__(self, log_text: str):
        self.log_text = log_text

    def parse(self):
        lines = self.log_text.splitlines()
        levels = Counter()
        events = []
        for line in lines:
            if "ERROR" in line:
                levels["ERROR"] += 1
                events.append(("ERROR", line))
            elif "WARNING" in line:
                levels["WARNING"] += 1
                events.append(("WARNING", line))
            elif "INFO" in line:
                levels["INFO"] += 1
                events.append(("INFO", line))
            else:
                levels["DEBUG"] += 1
                events.append(("DEBUG", line))
        return {
            "total_lines": len(lines),
            "level_counts": dict(levels),
            "events": events
        }
